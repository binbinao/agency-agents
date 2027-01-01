#!/usr/bin/env python3
"""Seed the ecommerce schema with realistic synthetic data.

- products: 500k rows, 35 categories, globally skewed brand weights
  (华为 ~15%) so prefix searches produce realistic hit sets, from a few
  rows up to ~75k rows for the worst-case single-brand prefix
- users: 100k active + 500 soft-deleted-and-re-registered email pairs
  (exercises the active_email generated-column uniqueness) + 500
  soft-deleted-only users

Usage:
  python3 seed.py --host 127.0.0.1 --port 3307
Requires schema.sql loaded first.
"""
import argparse
import random

import pymysql

CATEGORY_GROUPS = {
    "手机数码": (["手机", "耳机", "平板", "手表", "充电器"], (199, 15999)),
    "电脑办公": (["笔记本", "台式机", "显示器", "键盘", "鼠标"], (999, 29999)),
    "家用电器": (["冰箱", "洗衣机", "空调", "微波炉", "电饭煲"], (499, 19999)),
    "厨具餐具": (["炒锅", "刀具", "保鲜盒", "砧板"], (19, 2999)),
    "服饰内衣": (["T恤", "连衣裙", "卫衣", "牛仔裤"], (29, 1999)),
    "运动户外": (["跑步鞋", "瑜伽垫", "帐篷", "羽毛球拍"], (39, 4999)),
    "美妆个护": (["面霜", "精华", "洗发水", "电动牙刷"], (19, 1299)),
    "食品生鲜": (["坚果", "咖啡豆", "牛排", "大米"], (9, 899)),
}

# Weighted brand pool. The skew is deliberate: common prefixes (华为 ~15%)
# create large hit sets that stress the search paths.
BRAND_WEIGHTS = {
    "华为": 15, "小米": 12, "苹果": 10, "美的": 8, "耐克": 7, "海尔": 6,
    "索尼": 5, "联想": 5, "戴森": 4, "飞利浦": 4, "优衣库": 4, "松下": 3,
    "格力": 3, "乐高": 2, "迪卡侬": 2, "三只松鼠": 2, "无印良品": 2, "苏泊尔": 2,
}
VARIANTS = ["", "Pro", "Max", "S", "Ultra", "青春版", "旗舰版", "Plus"]
PROMO = ["", "", "", " 官方旗舰", " 爆款", " 新品"]

# Placeholder digest — seed data is for perf testing, not for logging in.
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$c2FsdA$c2FsdGVkc2FsdGVkc2FsdGVkc2FsdA"


def insert_batches(cur, sql, rows, batch=2000, label=""):
    for i in range(0, len(rows), batch):
        cur.executemany(sql, rows[i:i + batch])
        print(f"\r  {label} {min(i + batch, len(rows))}/{len(rows)}", end="", flush=True)
    print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=3306)
    ap.add_argument("--user", default="root")
    ap.add_argument("--password", default="")
    ap.add_argument("--products", type=int, default=500_000)
    ap.add_argument("--users", type=int, default=100_000)
    args = ap.parse_args()

    random.seed(20260923)
    conn = pymysql.connect(host=args.host, port=args.port, user=args.user,
                           password=args.password, database="ecommerce",
                           charset="utf8mb4", autocommit=False)
    cur = conn.cursor()

    # ---- categories: (name, price_lo, price_hi) ----
    cat_specs = []
    for nouns, (lo, hi) in CATEGORY_GROUPS.values():
        cat_specs.extend((n, lo, hi) for n in nouns)
    cur.executemany("INSERT INTO categories (name) VALUES (%s)",
                    [(c[0],) for c in cat_specs])
    cur.execute("SELECT id FROM categories")
    cat_ids = [r[0] for r in cur.fetchall()]
    id_of = {c[0]: cid for c, cid in zip(cat_specs, cat_ids)}
    print(f"categories: {len(cat_ids)}")

    # ---- products ----
    brands = list(BRAND_WEIGHTS)
    weights = [BRAND_WEIGHTS[b] for b in brands]
    nouns = [c[0] for c in cat_specs]
    rows = []
    for _ in range(args.products):
        brand = random.choices(brands, weights)[0]
        noun = random.choice(nouns)
        variant = random.choice(VARIANTS)
        if random.random() < 0.7:
            variant += str(random.randint(1, 99))
        name = f"{brand}{noun}{variant}{random.choice(PROMO)}"
        lo, hi = cat_specs[nouns.index(noun)][1:3]
        price = random.randint(lo * 100, hi * 100) / 100
        rows.append((id_of[noun], name, price))
    insert_batches(cur, "INSERT INTO products (category_id, name, price) "
                        "VALUES (%s, %s, %s)", rows, label="products")

    # ---- users ----
    rows = [(f"user{i:07d}@example.com", DUMMY_HASH, f"用户{i}", None)
            for i in range(1, args.users + 1)]
    # 500 emails: soft-deleted account, then re-registered by a new active row
    for i in range(500):
        email = f"recycle{i:04d}@example.com"
        rows.append((email, DUMMY_HASH, f"旧用户{i}", "2025-01-01 00:00:00"))
        rows.append((email, DUMMY_HASH, f"新用户{i}", None))
    # 500 soft-deleted-only accounts (email burned, not re-registered)
    for i in range(500):
        rows.append((f"gone{i:04d}@example.com", DUMMY_HASH, f"注销用户{i}",
                     "2025-06-01 00:00:00"))
    insert_batches(cur, "INSERT INTO users (email, password_hash, nickname, deleted_at) "
                        "VALUES (%s, %s, %s, %s)", rows, label="users")

    conn.commit()
    cur.execute("ANALYZE TABLE products")
    cur.execute("ANALYZE TABLE users")
    conn.commit()

    cur.execute("SELECT COUNT(*) FROM products")
    n_products = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM users")
    n_users = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM users WHERE deleted_at IS NOT NULL")
    n_deleted = cur.fetchone()[0]
    print(f"done: products={n_products}, users={n_users} (soft-deleted={n_deleted})")
    conn.close()


if __name__ == "__main__":
    main()
