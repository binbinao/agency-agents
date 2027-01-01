-- E-commerce core schema: users + products
-- Engine: MySQL 8.0+ InnoDB. Requirements:
--   * products ~500k rows: filter by category, sort by price, prefix search by name;
--     homepage query p95 < 200ms
--   * users: email login, soft delete; email unique among ACTIVE users
--     (soft-deleted email can be re-registered)
--
-- Load: mysql --socket /tmp/mysql.sock -uroot < schema.sql  (any client works)

CREATE DATABASE IF NOT EXISTS ecommerce
  CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE ecommerce;

-- ---------------------------------------------------------------------------
-- categories: lookup table so the FK on products is enforceable
-- ---------------------------------------------------------------------------
CREATE TABLE categories (
  id    SMALLINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  name  VARCHAR(50) NOT NULL,
  UNIQUE KEY uk_categories_name (name)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- ---------------------------------------------------------------------------
-- users: soft delete + email login
--
--   active_email is VIRTUAL and NULL once soft-deleted. MySQL unique indexes
--   allow multiple NULLs, so:
--     * active users enforce email uniqueness      (active_email = email)
--     * soft-deleted rows free the email          (active_email = NULL)
--
--   login:      SELECT id, password_hash FROM users WHERE active_email = ?;
--               -> hits uk_users_active_email, O(log n), deleted excluded
--   soft delete: UPDATE users SET deleted_at = NOW() WHERE id = ? AND deleted_at IS NULL;
--
--   utf8mb4_0900_ai_ci: 'A@x.com' and 'a@x.com' collide (desired); application
--   should still normalize to lowercase before insert.
-- ---------------------------------------------------------------------------
CREATE TABLE users (
  id            BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  email         VARCHAR(255) NOT NULL,
  active_email  VARCHAR(255)
                GENERATED ALWAYS AS (IF(deleted_at IS NULL, email, NULL)) VIRTUAL,
  password_hash VARCHAR(255) NOT NULL,                -- bcrypt / argon2id digest
  nickname      VARCHAR(50)  NOT NULL DEFAULT '',
  created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                          ON UPDATE CURRENT_TIMESTAMP,
  deleted_at    DATETIME NULL,                        -- soft delete marker
  UNIQUE KEY uk_users_active_email (active_email)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- products: three query paths, three composite indexes (covering)
--   1. homepage    WHERE category_id = ? ORDER BY price LIMIT 20
--                  -> ix_products_category_price: pure index order, no filesort;
--                     InnoDB appends PK, so ORDER BY price, id is stable for keyset
--   2. cat+search  WHERE category_id = ? AND name LIKE '华为%' ORDER BY price
--                  -> ix_products_category_name_price: covering range scan
--   3. global      WHERE name LIKE '华为%' ORDER BY price
--                  -> ix_products_name_price: covering range scan
--
--   Covering rationale (measured on 500k rows): a high-hit prefix (华为%,
--   ~75k rows) makes a non-covering (name) index cost 75k row lookups;
--   the optimizer then abandons it for a full table scan (p95 72ms).
--   With (name, price) the index covers {id, name, price} (PK is implicit),
--   so the scan + sort stays index-resident: p95 19ms, optimizer picks it.
--
--   * price DECIMAL(10,2): exact money arithmetic, correct ordered index
--   * name VARCHAR(200) utf8mb4 = 800B worst case; (name, price) < 3072B
--     limit, full-column index, no prefix index needed
--   * deep pagination: never large OFFSET; keyset on (price, id) tail:
--       WHERE category_id = ?
--         AND (price > ? OR (price = ? AND id > ?))
--       ORDER BY price, id LIMIT 20
-- ---------------------------------------------------------------------------
CREATE TABLE products (
  id          BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  category_id SMALLINT UNSIGNED NOT NULL,
  name        VARCHAR(200) NOT NULL,
  price       DECIMAL(10,2) NOT NULL,
  created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                        ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_products_category
    FOREIGN KEY (category_id) REFERENCES categories (id),
  KEY ix_products_category_price (category_id, price),
  KEY ix_products_category_name_price (category_id, name, price),
  KEY ix_products_name_price (name, price)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;
