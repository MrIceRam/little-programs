-- Запустить после импорта mysql8 в чистую учебную базу.
-- В сериях из четырёх EXPLAIN ANALYZE первый запуск служит для прогрева.
USE optimization_lab_full;
SELECT VERSION(), DATABASE();

SELECT 'customers' AS tbl, COUNT(*) AS n FROM customers UNION ALL
SELECT 'categories' AS tbl, COUNT(*) AS n FROM categories UNION ALL
SELECT 'suppliers' AS tbl, COUNT(*) AS n FROM suppliers UNION ALL
SELECT 'warehouses' AS tbl, COUNT(*) AS n FROM warehouses UNION ALL
SELECT 'products' AS tbl, COUNT(*) AS n FROM products UNION ALL
SELECT 'orders' AS tbl, COUNT(*) AS n FROM orders UNION ALL
SELECT 'order_items' AS tbl, COUNT(*) AS n FROM order_items UNION ALL
SELECT 'payments' AS tbl, COUNT(*) AS n FROM payments UNION ALL
SELECT 'shipments' AS tbl, COUNT(*) AS n FROM shipments UNION ALL
SELECT 'reviews' AS tbl, COUNT(*) AS n FROM reviews;

SHOW INDEX FROM orders;

SHOW INDEX FROM order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE customer_id = 141;

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_id = 10000;

SELECT COUNT(*) FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

SELECT COUNT(*) FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

SELECT COUNT(*) FROM orders WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

SELECT COUNT(*) FROM orders WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

CREATE INDEX idx_lab_orders_date ON orders(order_date);

ANALYZE TABLE orders, order_items;

SELECT table_name, index_name, seq_in_index, column_name
FROM information_schema.statistics
WHERE table_schema = DATABASE() AND table_name IN ('orders','order_items')
ORDER BY table_name, index_name, seq_in_index;

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

