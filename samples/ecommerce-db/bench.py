#!/usr/bin/env python3
"""Verification harness for the ecommerce schema.

Checks, in order:
  1. EXPLAIN asserts — every query shape must hit its composite index, no full
     table scan (parses MySQL 8 tree-style EXPLAIN FORMAT=JSON output)
  2. Latency benchmark — n=300 per shape (warmup 30); targeted shapes must hit
     p95 < 200ms
  3. Soft-delete behavior — duplicate active email rejected; after soft delete
     the email is re-registerable; login lookup (active_email) sees only the
     new row
  4. Deep pagination — OFFSET vs keyset (price, id) comparison (informational)

Exit code 0  <=>  all asserts pass and every targeted shape meets p95 < 200ms.

Usage:
  python3 bench.py --host 127.0.0.1 --port 3306
Requires seed.py run first.
"""
import argparse
import json
import os
import random
import sys
import time

import pymysql

TARGET_P95_MS = 200.0
N = 300
WARMUP = 30

PREFIXES = ["华为", "小米", "苹果", "美的", "耐克", "海尔", "索尼", "戴森",
            "飞利浦", "苏泊尔"]


def build_shapes(cat_ids):
    return [
        {
            "name": "homepage: category + price sort",
            "sql": "SELECT id, name, price FROM products "
                   "WHERE category_id = %s ORDER BY price LIMIT 20",
            "params": lambda: (random.choice(cat_ids),),
            "expect_key": {"ix_products_category_price"},
            "expect_type": {"ref", "index", "range"},
            "target": True,
        },
        {
            "name": "category + name prefix + price sort",
            "sql": "SELECT id, name, price FROM products "
                   "WHERE category_id = %s AND name LIKE %s "
                   "ORDER BY price LIMIT 20",
            "params": lambda: (random.choice(cat_ids),
                               random.choice(PREFIXES) + "%"),
            # Either plan is acceptable: covering range on (cat,name,price),
            # or scan on (cat,price) in price order filtering the prefix.
            "expect_key": {"ix_products_category_name_price",
                           "ix_products_category_price"},
            "expect_type": {"ref", "index", "range"},
            "target": True,
        },
        {
            "name": "global name prefix + price sort",
            "sql": "SELECT id, name, price FROM products "
                   "WHERE name LIKE %s ORDER BY price LIMIT 20",
            "params": lambda: (random.choice(PREFIXES) + "%",),
            # Either covering plan is fine: direct range on (name, price),
            # or skip scan on (category_id, name, price) — both measured
            # p95 < 25ms on the worst prefix.
            "expect_key": {"ix_products_name_price",
                           "ix_products_category_name_price"},
            "expect_type": {"range", "index"},
            "target": True,
        },
        {
            # Adversarial: single brand prefix matches ~15% of the table.
            # The covering indexes keep this index-resident; the optimizer
            # may pick either (skip scan vs direct range), both ~20ms p95.
            "name": "worst-case prefix (华为%, ~75k rows)",
            "sql": "SELECT id, name, price FROM products "
                   "WHERE name LIKE %s ORDER BY price LIMIT 20",
            "params": lambda: ("华为%",),
            "expect_key": {"ix_products_name_price",
                           "ix_products_category_name_price"},
            "expect_type": {"range", "index"},
            "target": True,
        },
    ]


def timed(cur, sql, params):
    t0 = time.perf_counter()
    cur.execute(sql, params)
    cur.fetchall()
    return (time.perf_counter() - t0) * 1000.0


def bench_shape(cur, shape, n, warmup):
    for _ in range(warmup):
        cur.execute(shape["sql"], shape["params"]())
        cur.fetchall()
    lat = sorted(timed(cur, shape["sql"], shape["params"]()) for _ in range(n))

    def pct(p):
        return lat[min(int(p * (len(lat) - 1) + 0.5), len(lat) - 1)]

    return {"p50": pct(0.50), "p95": pct(0.95), "p99": pct(0.99), "max": lat[-1]}


def walk_plan(node, out):
    """Collect every (index_name, access_type) from an EXPLAIN JSON tree.

    Handles both the MySQL 8 classic format (rows with key/type columns) and
    the MySQL 26 tree format (query_plan.inputs[] with index_name/access_type).
    """
    if isinstance(node, dict):
        if "index_name" in node:
            out.append((node["index_name"], node.get("access_type", "?")))
        for v in node.values():
            walk_plan(v, out)
    elif isinstance(node, list):
        for v in node:
            walk_plan(v, out)


def explain_assert(conn, shape, failures):
    """Run EXPLAIN, assert index usage; return {'key', 'type'} summary."""
    cur = conn.cursor()
    params = shape["params"]()
    cur.execute("EXPLAIN FORMAT=JSON " + shape["sql"], params)
    raw = cur.fetchone()[0]

    # Classic format: row of columns including 'key' and 'type'
    if isinstance(raw, str) and raw.strip().startswith("{"):
        plan = json.loads(raw)
        pairs = []
        walk_plan(plan.get("query_plan", plan), pairs)
        table_scan = any("Table scan" in str(n.get("operation", ""))
                         for n in [plan] if isinstance(n, dict))
        if not pairs:
            failures.append(f"{shape['name']}: no index access in plan; "
                            f"plan head={json.dumps(plan)[:150]}")
            return {"key": "NONE", "type": "NONE"}
        key, access = pairs[0]
    else:
        cur.execute("EXPLAIN " + shape["sql"], params)
        cols = [d[0] for d in cur.description]
        ex = dict(zip(cols, cur.fetchone()))
        key, access = ex.get("key"), ex.get("type")
        table_scan = access == "ALL"

    if table_scan:
        failures.append(f"{shape['name']}: full table scan in plan")
    if key not in shape["expect_key"]:
        failures.append(f"{shape['name']}: EXPLAIN key={key}, "
                        f"expected one of {sorted(shape['expect_key'])}")
    elif access not in shape["expect_type"]:
        failures.append(f"{shape['name']}: EXPLAIN type={access}, "
                        f"expected one of {sorted(shape['expect_type'])}")
    return {"key": key, "type": access}


def soft_delete_test(conn, failures):
    cur = conn.cursor()
    email = "zz-bench-softdel@example.com"
    cur.execute("DELETE FROM users WHERE email = %s", (email,))
    conn.commit()

    cur.execute("INSERT INTO users (email, password_hash, nickname) "
                "VALUES (%s, %s, %s)", (email, "hash1", "bench"))
    conn.commit()

    try:
        cur.execute("INSERT INTO users (email, password_hash, nickname) "
                    "VALUES (%s, %s, %s)", (email, "hash2", "bench-dup"))
        conn.commit()
        failures.append("soft-delete: duplicate ACTIVE email was accepted "
                        "(expected IntegrityError)")
    except pymysql.err.IntegrityError:
        conn.rollback()

    cur.execute("UPDATE users SET deleted_at = NOW() "
                "WHERE email = %s AND deleted_at IS NULL", (email,))
    conn.commit()

    cur.execute("SELECT id FROM users WHERE active_email = %s", (email,))
    if cur.fetchall():
        failures.append("soft-delete: login lookup still finds the "
                        "soft-deleted user")

    cur.execute("INSERT INTO users (email, password_hash, nickname) "
                "VALUES (%s, %s, %s)", (email, "hash3", "bench-reborn"))
    conn.commit()

    cur.execute("SELECT nickname FROM users WHERE active_email = %s", (email,))
    rows = cur.fetchall()
    if len(rows) != 1 or rows[0][0] != "bench-reborn":
        failures.append(f"soft-delete: expected exactly 1 active row after "
                        f"re-registration, got {rows}")

    cur.execute("SELECT COUNT(*) FROM users WHERE email = %s", (email,))
    if cur.fetchone()[0] != 2:
        failures.append("soft-delete: expected 2 total rows for audit view")

    cur.execute("DELETE FROM users WHERE email = %s", (email,))
    conn.commit()


def deep_pagination(conn, failures):
    cur = conn.cursor()
    cur.execute("SELECT category_id, COUNT(*) AS c FROM products "
                "GROUP BY category_id ORDER BY c DESC LIMIT 1")
    cat_id, cnt = cur.fetchone()
    # Deep page: ~90% into the largest category. A fixed "-30k from the end"
    # degenerates to offset 0 when no category has 30k rows.
    offset = int(cnt * 0.9)

    cur.execute("SELECT price, id FROM products WHERE category_id = %s "
                "ORDER BY price, id LIMIT 1 OFFSET %s", (cat_id, offset))
    price, pid = cur.fetchone()

    keyset_shape = {
        "name": "deep keyset pagination",
        "sql": ("SELECT id, name, price FROM products WHERE category_id = %s "
                "AND (price > %s OR (price = %s AND id > %s)) "
                "ORDER BY price, id LIMIT 20"),
        "params": lambda: (cat_id, price, price, pid),
        "expect_key": {"ix_products_category_price"},
        "expect_type": {"ref", "index", "range"},
    }
    ex = explain_assert(conn, keyset_shape, failures)

    n, warm = 50, 5
    keyset = bench_shape(cur, keyset_shape, n, warm)
    offset_shape = {
        "name": "deep OFFSET pagination",
        "sql": ("SELECT id, name, price FROM products WHERE category_id = %s "
                "ORDER BY price LIMIT 20 OFFSET %s"),
        "params": lambda: (cat_id, offset),
    }
    off = bench_shape(cur, offset_shape, n, warm)

    print(f"\n== Deep pagination (category {cat_id}, {cnt} rows, "
          f"page at offset {offset}, n={n}) ==")
    print(f"  keyset (price,id): p50={keyset['p50']:.2f}ms "
          f"p95={keyset['p95']:.2f}ms  [key={ex['key']}, type={ex['type']}]")
    print(f"  OFFSET {offset}:   p50={off['p50']:.2f}ms p95={off['p95']:.2f}ms")
    return keyset, off


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default=os.environ.get("MYSQL_HOST", "127.0.0.1"))
    ap.add_argument("--port", type=int,
                    default=int(os.environ.get("MYSQL_PORT", "3306")))
    ap.add_argument("--user", default=os.environ.get("MYSQL_USER", "root"))
    ap.add_argument("--password", default=os.environ.get("MYSQL_PASSWORD", ""))
    ap.add_argument("--n", type=int, default=N)
    args = ap.parse_args()

    random.seed(42)
    conn = pymysql.connect(host=args.host, port=args.port, user=args.user,
                           password=args.password, database="ecommerce",
                           charset="utf8mb4")
    cur = conn.cursor()

    cur.execute("SELECT VERSION()")
    version = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM products")
    n_products = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM users")
    n_users = cur.fetchone()[0]
    cur.execute("SELECT id FROM categories")
    cat_ids = [r[0] for r in cur.fetchall()]

    print(f"MySQL {version} | products={n_products} users={n_users} "
          f"categories={len(cat_ids)} | n={args.n}, warmup={WARMUP}")

    failures = []
    shapes = build_shapes(cat_ids)

    print("\n== EXPLAIN asserts + latency ==")
    header = (f"  {'shape':<42} {'key':<36} {'type':<6} "
              f"{'p50':>8} {'p95':>8} {'p99':>8} {'max':>8}")
    print(header)
    for shape in shapes:
        ex = explain_assert(conn, shape, failures)
        stats = bench_shape(cur, shape, args.n, WARMUP)
        ok_ex = "PASS" if ex["key"] in shape["expect_key"] else "FAIL"
        ok_t = "PASS" if stats["p95"] < TARGET_P95_MS else "FAIL"
        print(f"  {shape['name']:<42} {str(ex['key']):<36} {ex['type']:<6} "
              f"{stats['p50']:>7.2f} {stats['p95']:>7.2f} {stats['p99']:>7.2f} "
              f"{stats['max']:>7.2f}  (explain:{ok_ex} p95<200ms:{ok_t})")
        if shape["target"] and stats["p95"] >= TARGET_P95_MS:
            failures.append(f"{shape['name']}: p95={stats['p95']:.1f}ms "
                            f">= {TARGET_P95_MS:.0f}ms target")

    print("\n== Soft-delete behavior ==")
    before = len(failures)
    soft_delete_test(conn, failures)
    print("  PASS" if len(failures) == before else "  FAIL (see failures)")

    deep_pagination(conn, failures)

    print("\n== Summary ==")
    if failures:
        for f in failures:
            print(f"  FAIL {f}")
        sys.exit(1)
    print("  ALL CHECKS PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
