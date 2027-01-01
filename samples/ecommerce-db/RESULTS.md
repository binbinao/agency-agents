# E-commerce Schema Design — Verified Results

**Date:** 2026-09-23 · **Engine:** MySQL 26.7.0 (Homebrew, local) ·
**Dataset:** 500,000 products · 101,500 users (1,000 soft-deleted) · 35 categories

## Schema summary

| Table | Key design element | Why |
|---|---|---|
| `users` | `active_email` VIRTUAL generated column + `UNIQUE(active_email)` | MySQL lacks partial indexes. Generated column is `email` while active, `NULL` after soft delete; unique index ignores NULLs → active-email uniqueness + re-registration after deletion, both enforced by the DB, zero application logic. Login is `WHERE active_email = ?` — index lookup that can't return deleted rows. |
| `products` | Covering composite indexes | `(category_id, price)` for homepage; `(category_id, name, price)` and `(name, price)` for search. Secondary indexes implicitly carry the PK, so `{id, name, price}` queries never touch the clustered index. |

DDL: [`schema.sql`](schema.sql) · Seed: [`seed.py`](seed.py) · Harness: [`bench.py`](bench.py)

## Measured results (n=300/shape, warmup=30, buffer pool 512M)

| Query shape | Index used | p50 | p95 | p99 | Target |
|---|---|---|---|---|---|
| Homepage: category + price sort | `ix_products_category_price` | 0.31ms | **0.36ms** | 0.42ms | < 200ms ✅ |
| Category + name prefix + price sort | `ix_products_category_name_price` | 0.39ms | **0.67ms** | 0.76ms | < 200ms ✅ |
| Global name prefix + price sort | `ix_products_name_price` / skip scan | 7.76ms | **20.03ms** | 20.27ms | < 200ms ✅ |
| Worst case: `华为%` (~15% of table) | covering skip scan | 19.97ms | **20.57ms** | 22.19ms | < 200ms ✅ |

Soft-delete behavior: duplicate active email rejected (`IntegrityError`), deleted
user invisible to login lookup, email re-registerable after deletion, audit rows
preserved — **PASS**.

Deep pagination (largest category, page at offset 13,034):

| Method | p50 | p95 |
|---|---|---|
| Keyset `(price, id) > (…)` | 0.22ms | **0.27ms** |
| `OFFSET 13034` | 6.20ms | **8.92ms** |

Use keyset pagination beyond the first few pages; OFFSET cost grows linearly.

## Findings that shaped the design

1. **Covering indexes are load-bearing.** Initially `(name)` alone: for a
   high-hit prefix (`华为%`, ~75k rows) the optimizer *abandoned* the index for
   a full table scan (p95 72ms — passing, but fragile and 3.8× slower).
   Extending to `(name, price)` keeps the scan index-resident: p95 19ms, and
   the optimizer picks it voluntarily.
2. **Skip scan is a bonus, not a dependency.** For global prefix search MySQL
   sometimes chooses a covering skip scan on `(category_id, name, price)`
   instead of `(name, price)` (20.6ms vs 18.5ms at worst). Both plans meet
   target; the dedicated `(name, price)` index is kept for predictability.
3. **Virtual vs STORED generated column:** VIRTUAL chosen — the unique index
   stores generated values either way; STORED would just duplicate `email` in
   the row for no gain.

## Reproduction

```bash
mysql --socket /tmp/mysql.sock -uroot < schema.sql
python3 seed.py                      # ~9s for 500k products
python3 bench.py                     # full verification, exit 0 = all pass
```

`bench.py` exits non-zero if any EXPLAIN regresses to a non-index plan, any
targeted shape misses p95 < 200ms, or soft-delete semantics break — usable as
a regression gate after schema changes.

## Operational notes

- **Sort stability:** InnoDB secondary indexes carry the PK tail, so
  `ORDER BY price, id` (keyset cursor) is pure index order — no ties issue.
- **Collation:** `utf8mb4_0900_ai_ci` treats `A@x.com` = `a@x.com` (desired for
  login); normalize to lowercase at the application boundary anyway.
- **Soft-delete caveat:** `SELECT COUNT(*)`-style audits see deleted rows;
  all account-facing queries must go through `active_email` / `deleted_at IS NULL`.
- **Not covered here:** order/line-item tables, inventory, category trees —
  out of scope for this design.
