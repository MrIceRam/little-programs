-- PostgreSQL 14+. Create/connect to database optimization_lab_full first.
-- psql: createdb optimization_lab_full; psql -d optimization_lab_full -f 01_schema.sql
BEGIN;
DROP TABLE IF EXISTS reviews CASCADE;
DROP TABLE IF EXISTS shipments CASCADE;
DROP TABLE IF EXISTS payments CASCADE;
DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS customers CASCADE;
DROP TABLE IF EXISTS warehouses CASCADE;
DROP TABLE IF EXISTS suppliers CASCADE;
DROP TABLE IF EXISTS categories CASCADE;
CREATE TABLE categories (category_id INTEGER PRIMARY KEY,category_name VARCHAR(100) NOT NULL);
CREATE TABLE suppliers (supplier_id INTEGER PRIMARY KEY,supplier_name VARCHAR(100) NOT NULL,country VARCHAR(60) NOT NULL);
CREATE TABLE warehouses (warehouse_id INTEGER PRIMARY KEY,warehouse_name VARCHAR(100) NOT NULL,city VARCHAR(60) NOT NULL);
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY,full_name VARCHAR(120) NOT NULL,email VARCHAR(150) NOT NULL,region VARCHAR(40) NOT NULL,registered_at DATE NOT NULL);
CREATE TABLE products (product_id INTEGER PRIMARY KEY,product_name VARCHAR(120) NOT NULL,category_id INTEGER NOT NULL,supplier_id INTEGER NOT NULL,warehouse_id INTEGER NOT NULL,price DECIMAL(12,2) NOT NULL,is_active SMALLINT NOT NULL);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY,customer_id INTEGER NOT NULL,order_date DATE NOT NULL,status VARCHAR(20) NOT NULL,channel VARCHAR(20) NOT NULL,total_amount DECIMAL(12,2) NOT NULL);
CREATE TABLE order_items (order_item_id INTEGER PRIMARY KEY,order_id INTEGER NOT NULL,product_id INTEGER NOT NULL,quantity INTEGER NOT NULL,unit_price DECIMAL(12,2) NOT NULL);
CREATE TABLE payments (payment_id INTEGER PRIMARY KEY,order_id INTEGER NOT NULL,method VARCHAR(30) NOT NULL,status VARCHAR(20) NOT NULL,paid_at DATE NOT NULL,amount DECIMAL(12,2) NOT NULL);
CREATE TABLE shipments (shipment_id INTEGER PRIMARY KEY,order_id INTEGER NOT NULL,warehouse_id INTEGER NOT NULL,shipped_at DATE NOT NULL,status VARCHAR(20) NOT NULL);
CREATE TABLE reviews (review_id INTEGER PRIMARY KEY,customer_id INTEGER NOT NULL,product_id INTEGER NOT NULL,rating SMALLINT NOT NULL,review_date DATE NOT NULL);
COMMIT;
