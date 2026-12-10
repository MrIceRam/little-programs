-- Практическая работа № 5. Производство кофе. MySQL 8.0.
-- Пункты 1–2: модель coffee.mwb и перенос из coffee_backup.sql.
-- Импортировать дамп в пустой экземпляр MySQL перед запуском этого файла.
USE coffee;
SET NAMES utf8mb4;

-- Пункт 3. Изменение данных. Учебная строка не сохраняется.
START TRANSACTION;
INSERT INTO delivery_to (name, quantity_kg, time, from_location)
VALUES ('Учебная поставка', 120, '2026-10-08 09:00:00', 'Бразилия');
SET @demo_delivery = LAST_INSERT_ID();
SELECT id, name, quantity_kg FROM delivery_to WHERE id = @demo_delivery;

UPDATE delivery_to SET quantity_kg = 140 WHERE id = @demo_delivery;
SELECT id, name, quantity_kg FROM delivery_to WHERE id = @demo_delivery;

DELETE FROM delivery_to WHERE id = @demo_delivery;
SELECT COUNT(*) AS remaining_demo_rows FROM delivery_to WHERE id = @demo_delivery;
ROLLBACK;

-- Пункт 4. Проекция, фильтрация, сортировка, соединения и операции над множествами.
-- 4.1. Партии от 150 кг с поставщиками, сначала самые тяжёлые.
SELECT p.name AS product, d.name AS supplier, p.size AS weight_kg
FROM product AS p
JOIN delivery_to AS d ON d.id = p.delivery_to_id
WHERE p.size >= 150
ORDER BY p.size DESC, p.id;

-- 4.2. Заказы, для которых доставляли готовую продукцию.
SELECT o.id AS order_id, d.location, p.quantity
FROM `order` AS o
JOIN delivery AS d ON d.order_id = o.id
JOIN ready_product AS p ON p.id = d.ready_product_id
WHERE p.ready_status = 'готов'
ORDER BY o.id;

-- 4.3. Поставки с суммарной массой партий от 150 кг.
SELECT d.id, d.name AS supplier, COUNT(*) AS positions, SUM(p.size) AS weight_kg
FROM delivery_to AS d
JOIN product AS p ON p.delivery_to_id = d.id
WHERE p.size > 0
GROUP BY d.id, d.name
HAVING SUM(p.size) >= 150
ORDER BY weight_kg DESC, d.id;

-- 4.4. Товары с обжаркой ИЛИ с записью о браке.
SELECT product_id FROM cooking
UNION
SELECT product_id FROM brak
ORDER BY product_id;

-- 4.5. Товары из Бразилии ИЛИ Колумбии.
SELECT p.name FROM product AS p
JOIN delivery_to AS d ON d.id = p.delivery_to_id WHERE d.from_location = 'Бразилия'
UNION
SELECT p.name FROM product AS p
JOIN delivery_to AS d ON d.id = p.delivery_to_id WHERE d.from_location = 'Колумбия'
ORDER BY name;

-- 4.6. Фасовки, где упаковано от 300 единиц, или где есть готовый продукт.
SELECT id AS package_id FROM package WHERE quantity >= 300
UNION
SELECT package_id FROM ready_product WHERE ready_status = 'готов'
ORDER BY package_id;

-- 4.7. Товары, у которых есть И обжарка, И брак.
SELECT p.id, p.name FROM product AS p
WHERE EXISTS (SELECT 1 FROM cooking AS c WHERE c.product_id = p.id)
  AND EXISTS (SELECT 1 FROM brak AS b WHERE b.product_id = p.id)
ORDER BY p.id;

-- 4.8. Фасовки от 300 единиц, для которых есть готовая продукция.
SELECT p.id, p.quantity FROM package AS p
WHERE p.quantity >= 300
  AND EXISTS (SELECT 1 FROM ready_product AS r
              WHERE r.package_id = p.id AND r.ready_status = 'готов')
ORDER BY p.id;

-- 4.9. Заказы в октябре, для которых зарегистрирована доставка в Москву.
SELECT o.id, o.time FROM `order` AS o
WHERE o.time >= '2026-10-01' AND o.time < '2026-11-01'
  AND EXISTS (SELECT 1 FROM delivery AS d
              WHERE d.order_id = o.id AND d.location LIKE 'Москва%')
ORDER BY o.id;

-- 4.10. Товары с браком, которые пока не обжаривали.
SELECT p.id, p.name FROM product AS p
WHERE EXISTS (SELECT 1 FROM brak AS b WHERE b.product_id = p.id)
  AND NOT EXISTS (SELECT 1 FROM cooking AS c WHERE c.product_id = p.id)
ORDER BY p.id;

-- 4.11. Заказы без зарегистрированной доставки.
SELECT o.id, o.time FROM `order` AS o
WHERE NOT EXISTS (SELECT 1 FROM delivery AS d WHERE d.order_id = o.id)
ORDER BY o.id;

-- 4.12. Фасовки без записей со статусом «готов».
SELECT p.id, p.quantity FROM package AS p
WHERE NOT EXISTS (SELECT 1 FROM ready_product AS r
                  WHERE r.package_id = p.id AND r.ready_status = 'готов')
ORDER BY p.id;

-- 4.13–4.14. Группировка по дате и статусу.
SELECT DATE(time) AS order_date, COUNT(*) AS orders_count
FROM `order` GROUP BY DATE(time) ORDER BY order_date;

SELECT ready_status, SUM(quantity) AS units
FROM ready_product GROUP BY ready_status ORDER BY ready_status;

-- Деление. Товары, обжаренные во все указанные объёмы (120 и 50 кг).
WITH target_weights AS (
    SELECT 120 AS weight_kg
    UNION ALL SELECT 50
)
SELECT p.id, p.name FROM product AS p
WHERE NOT EXISTS (
    SELECT 1 FROM target_weights AS w
    WHERE NOT EXISTS (
        SELECT 1 FROM cooking AS c
        WHERE c.product_id = p.id AND c.quantity_kg = w.weight_kg
    )
)
ORDER BY p.id;

CREATE OR REPLACE VIEW pr5_product_supply AS
SELECT p.name AS product, d.name AS supplier, d.from_location, p.size AS weight_kg
FROM product AS p
JOIN delivery_to AS d ON d.id = p.delivery_to_id;

SELECT product, supplier, weight_kg FROM pr5_product_supply
WHERE from_location = 'Бразилия' ORDER BY product;

-- Пункт 5. Хранимая процедура, функция и триггер.
DROP PROCEDURE IF EXISTS pr5_delivery_summary;
DROP FUNCTION IF EXISTS pr5_batch_category;
DROP TRIGGER IF EXISTS pr5_check_ready_quantity;

DELIMITER //

CREATE PROCEDURE pr5_delivery_summary(
    IN p_delivery_id INT,
    OUT p_positions INT,
    OUT p_weight_kg DECIMAL(20, 0)
)
READS SQL DATA
BEGIN
    SELECT COUNT(*), COALESCE(SUM(size), 0)
      INTO p_positions, p_weight_kg
      FROM product
     WHERE delivery_to_id = p_delivery_id;
END //

CREATE FUNCTION pr5_batch_category(p_weight_kg INT)
RETURNS VARCHAR(10) CHARACTER SET utf8mb4
DETERMINISTIC
NO SQL
RETURN CASE
    WHEN p_weight_kg IS NULL THEN NULL
    WHEN p_weight_kg >= 200 THEN 'Крупная'
    ELSE 'Обычная'
END //

CREATE TRIGGER pr5_check_ready_quantity
BEFORE INSERT ON ready_product
FOR EACH ROW
BEGIN
    DECLARE v_package_quantity INT;

    SELECT MAX(quantity) INTO v_package_quantity
      FROM package
     WHERE id = NEW.package_id;

    IF NEW.quantity <= 0 OR NEW.quantity > v_package_quantity THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Количество должно быть от 1 до размера фасовки';
    END IF;
END //

DELIMITER ;

-- Проверка процедуры на первой поставке.
CALL pr5_delivery_summary(1, @positions, @weight_kg);
SELECT @positions AS positions, @weight_kg AS weight_kg;

-- Проверка функции на границе и на данных из таблицы.
SELECT pr5_batch_category(199) AS category_199,
       pr5_batch_category(200) AS category_200;
SELECT name, size AS weight_kg, pr5_batch_category(size) AS category
  FROM product
 ORDER BY id;

-- Корректная вставка проверяется внутри транзакции.
START TRANSACTION;
INSERT INTO ready_product (ready_status, quantity, package_id)
VALUES ('не готов', 130, 5);
SELECT package_id, quantity, ready_status
  FROM ready_product
 WHERE id = LAST_INSERT_ID();
ROLLBACK;

-- Отрицательная проверка выполняется отдельно, ожидается ошибка 1644 (45000).
-- INSERT INTO ready_product (ready_status, quantity, package_id)
-- VALUES ('не готов', 131, 5);
