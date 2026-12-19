-- Запустить один раз после практики 6 с сохранённым idx_lab_orders_date.
-- В сериях из четырёх EXPLAIN ANALYZE первый запуск служит для прогрева.
USE optimization_lab_full;
SELECT VERSION(), DATABASE();

SELECT COUNT(*) FROM orders WHERE customer_id = 141;

ANALYZE TABLE orders, order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

CREATE INDEX idx_lab_customer_date ON orders(customer_id, order_date);

ANALYZE TABLE orders, order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

DROP INDEX idx_lab_customer_date ON orders;

CREATE INDEX idx_lab_date_customer ON orders(order_date, customer_id);

ANALYZE TABLE orders, order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01' AND order_date < '2025-12-01';

DROP INDEX idx_lab_date_customer ON orders;

ANALYZE TABLE orders, order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01';

SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

CREATE INDEX idx_lab_self_items ON order_items(order_id, product_id, quantity);

ANALYZE TABLE orders, order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi FORCE INDEX (idx_lab_self_items)
  ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi FORCE INDEX (idx_lab_self_items)
  ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi FORCE INDEX (idx_lab_self_items)
  ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi FORCE INDEX (idx_lab_self_items)
  ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS units
FROM orders AS o
JOIN order_items AS oi FORCE INDEX (idx_lab_self_items)
  ON oi.order_id = o.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY units DESC, oi.product_id ASC
LIMIT 10;

