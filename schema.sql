-- schema.sql
-- Simple e‑commerce schema used for optimization demos
CREATE TABLE IF NOT EXISTS customers (
  id INT PRIMARY KEY,
  name VARCHAR(100),
  email VARCHAR(120),
  city VARCHAR(60)
);

CREATE TABLE IF NOT EXISTS products (
  id INT PRIMARY KEY,
  name VARCHAR(100),
  category VARCHAR(60),
  price DECIMAL(8,2)
);

CREATE TABLE IF NOT EXISTS orders (
  id INT PRIMARY KEY,
  customer_id INT,
  order_date DATE,
  total_amount DECIMAL(10,2)
  -- intentionally no index on (customer_id) for baseline
);

CREATE TABLE IF NOT EXISTS order_items (
  id INT PRIMARY KEY,
  order_id INT,
  product_id INT,
  quantity INT,
  line_total DECIMAL(10,2)
  -- intentionally no indexes for baseline
);
