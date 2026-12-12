-- Практическая работа № 5. Оськин В. А.
-- MySQL 8.0. Выполнять блоками в отдельной учебной базе.
-- Перед запуском импортировать исходные 01_schema.sql, 02_data.sql,
-- 03_constraints_indexes.sql из sql_optimization_lab/mysql8.
-- Для каждого сравнительного плана: 1 прогрев + 3 замера.
-- Время читать в конце actual time корневого узла.
USE optimization_lab_full;

-- Перед первым блоком и при повторном запуске сбрасываем индексы эксперимента.
-- Удаляются только перечисленные индексы, если они уже созданы.
SELECT COALESCE(
    CONCAT('ALTER TABLE orders ', GROUP_CONCAT(
        DISTINCT CONCAT('DROP INDEX `', INDEX_NAME, '`') ORDER BY INDEX_NAME
        SEPARATOR ', '
    )),
    'SELECT ''В orders нет индексов эксперимента'' AS status'
) INTO @reset_orders_indexes
FROM information_schema.statistics
WHERE table_schema = DATABASE()
  AND table_name = 'orders'
  AND index_name IN ('idx_lab_orders_date', 'idx_lab_customer_date', 'idx_lab_date_customer');

PREPARE reset_indexes FROM @reset_orders_indexes;
EXECUTE reset_indexes;
DEALLOCATE PREPARE reset_indexes;

SET @reset_items_index = IF(
    EXISTS (
        SELECT 1 FROM information_schema.statistics
        WHERE table_schema = DATABASE()
          AND table_name = 'order_items'
          AND index_name = 'idx_lab_self_items_cover'
    ),
    'DROP INDEX idx_lab_self_items_cover ON order_items',
    'SELECT ''В order_items нет индекса эксперимента'' AS status'
);

PREPARE reset_indexes FROM @reset_items_index;
EXECUTE reset_indexes;
DEALLOCATE PREPARE reset_indexes;

SELECT VERSION(), DATABASE();
SHOW INDEX FROM orders;
SHOW INDEX FROM order_items;
SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items;

-- 1. Планы по дате, покупателю и первичному ключу.

-- Поиск заказов за 1 января без индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2025-01-02';

-- Поиск заказов покупателя № 141
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141;

-- Поиск заказа № 10000 по первичному ключу
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_id = 10000;

-- 2. Индекс по дате. Сначала подсчёт заказов за каждый период, затем сравнение планов.
SELECT 'A' AS period, COUNT(*) AS matching_orders FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-01-02'
UNION ALL
SELECT 'B' AS period, COUNT(*) AS matching_orders FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2025-02-01'
UNION ALL
SELECT 'C' AS period, COUNT(*) AS matching_orders FROM orders
WHERE order_date >= '2025-11-01' AND order_date < '2025-12-01'
UNION ALL
SELECT 'D' AS period, COUNT(*) AS matching_orders FROM orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

-- 1 января — до добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2025-01-02';

-- Январь — до добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2025-02-01';

-- Ноябрь — до добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-11-01'
  AND order_date < '2025-12-01';

-- Весь 2025 год — до добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2026-01-01';

CREATE INDEX idx_lab_orders_date ON orders(order_date);
ANALYZE TABLE orders;
SHOW INDEX FROM orders;

-- 1 января — после добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2025-01-02';

-- Январь — после добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2025-02-01';

-- Ноябрь — после добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-11-01'
  AND order_date < '2025-12-01';

-- Весь 2025 год — после добавления индекса по дате
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_date >= '2025-01-01'
  AND order_date < '2026-01-01';

-- 3. Составные индексы. Сравнение двух порядков полей и планы соединения таблиц.
SELECT COUNT(*) AS orders_for_141 FROM orders WHERE customer_id = 141;

-- Заказы покупателя № 141 за январь — два отдельных индекса
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01'
  AND order_date < '2025-02-01';

-- Заказы покупателя № 141 за ноябрь — два отдельных индекса
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01'
  AND order_date < '2025-12-01';

CREATE INDEX idx_lab_customer_date ON orders(customer_id, order_date);
ANALYZE TABLE orders;
SHOW INDEX FROM orders;

-- Заказы покупателя № 141 за январь — составной индекс (покупатель, дата)
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01'
  AND order_date < '2025-02-01';

-- Заказы покупателя № 141 за ноябрь — составной индекс (покупатель, дата)
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01'
  AND order_date < '2025-12-01';

DROP INDEX idx_lab_customer_date ON orders;
CREATE INDEX idx_lab_date_customer ON orders(order_date, customer_id);
ANALYZE TABLE orders;
SHOW INDEX FROM orders;

-- Заказы покупателя № 141 за январь — составной индекс (дата, покупатель)
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-01-01'
  AND order_date < '2025-02-01';

-- Заказы покупателя № 141 за ноябрь — составной индекс (дата, покупатель)
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 141
  AND order_date >= '2025-11-01'
  AND order_date < '2025-12-01';

DROP INDEX idx_lab_date_customer ON orders;
ANALYZE TABLE orders;
SHOW INDEX FROM orders;
SHOW INDEX FROM order_items;

-- Соединение заказов с их позициями за 1 января
EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o
JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01'
  AND o.order_date < '2025-01-02';

-- Соединение заказов с их позициями за весь 2025 год
EXPLAIN ANALYZE
SELECT o.order_id, o.order_date, oi.product_id, oi.quantity
FROM orders AS o
JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-01-01'
  AND o.order_date < '2026-01-01';

-- 4. Последние цифры 17 → вариант № 4, месяц 1 + MOD(17, 12) = 6.
-- Сохранить результат до добавления индекса для сравнения всех строк.
SELECT oi.product_id, SUM(oi.quantity) AS total_quantity
FROM orders AS o
JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY total_quantity DESC, oi.product_id ASC
LIMIT 10;

-- Топ-10 товаров за июнь — план до добавления индекса по позициям заказа
EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS total_quantity
FROM orders AS o
JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY total_quantity DESC, oi.product_id ASC
LIMIT 10;

CREATE INDEX idx_lab_self_items_cover
ON order_items(order_id, product_id, quantity);
ANALYZE TABLE order_items;
SHOW INDEX FROM order_items;

-- Топ-10 товаров за июнь — план после добавления индекса по позициям заказа
EXPLAIN ANALYZE
SELECT oi.product_id, SUM(oi.quantity) AS total_quantity
FROM orders AS o
JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY total_quantity DESC, oi.product_id ASC
LIMIT 10;

-- Сравнить все 10 строк с результатом до создания индекса.
SELECT oi.product_id, SUM(oi.quantity) AS total_quantity
FROM orders AS o
JOIN order_items AS oi ON o.order_id = oi.order_id
WHERE o.order_date >= '2025-06-01' AND o.order_date < '2025-07-01'
GROUP BY oi.product_id
ORDER BY total_quantity DESC, oi.product_id ASC
LIMIT 10;
-- В проведённом опыте оптимизатор по-прежнему применял idx_order_items_order_id.
