-- cte.sql - L3 SQL for Data Science
-- Nested Queries, CASE and CTEs

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(50),
    age INT
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product VARCHAR(50),
    category VARCHAR(50),
    amount INT,
    order_date DATE
);

INSERT INTO customers VALUES
(1, 'Rahul', 'Bardoli', 21),
(2, 'Priya', 'Surat', 24),
(3, 'Amit', 'Navsari', 28),
(4, 'Sneha', 'Bardoli', 19),
(5, 'Vikram', 'Vyara', 32);

INSERT INTO orders VALUES
(101, 1, 'Laptop', 'Electronics', 45000, '2026-11-01'),
(102, 1, 'Mouse', 'Electronics', 800, '2026-11-05'),
(103, 2, 'Shirt', 'Fashion', 1200, '2026-11-02'),
(104, 2, 'Shoes', 'Fashion', 2500, '2026-11-10'),
(105, 3, 'Book', 'Education', 500, '2026-11-03'),
(106, 4, 'Phone', 'Electronics', 15000, '2026-11-07'),
(107, 5, 'Watch', 'Fashion', 5000, '2026-11-08');

-- 1. NESTED QUERY
SELECT customer_name, city FROM customers
WHERE customer_id IN (
    SELECT customer_id FROM orders
    GROUP BY customer_id
    HAVING SUM(amount) > (SELECT AVG(amount) FROM orders)
);

-- 2. CASE - Customer Segment
SELECT customer_name, age,
CASE
    WHEN age < 21 THEN 'Young'
    WHEN age BETWEEN 21 AND 28 THEN 'Adult'
    ELSE 'Senior'
END AS age_group
FROM customers;

-- 3. CASE - Order Segment
SELECT order_id, product, amount,
CASE
    WHEN amount >= 10000 THEN 'High Value'
    WHEN amount >= 1000 THEN 'Medium Value'
    ELSE 'Low Value'
END AS order_segment
FROM orders;

-- 4. CTE + CASE - Customer Segment (Main)
WITH total_sales AS (
    SELECT customer_id, SUM(amount) AS total_spent, COUNT(order_id) AS total_orders
    FROM orders GROUP BY customer_id
)
SELECT c.customer_name, c.city, t.total_spent, t.total_orders,
CASE
    WHEN t.total_spent >= 20000 THEN 'VIP Customer'
    WHEN t.total_spent >= 5000 THEN 'Regular Customer'
    ELSE 'New Customer'
END AS customer_segment
FROM customers c JOIN total_sales t ON c.customer_id = t.customer_id
ORDER BY t.total_spent DESC;

-- 5. CTE + CASE - City Segment
WITH city_sales AS (
    SELECT c.city, SUM(o.amount) AS total_revenue, COUNT(o.order_id) AS total_orders
    FROM customers c JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.city
)
SELECT city, total_revenue, total_orders,
CASE
    WHEN total_revenue >= 20000 THEN 'Top City'
    WHEN total_revenue >= 5000 THEN 'Growing City'
    ELSE 'Low City'
END AS city_segment
FROM city_sales ORDER BY total_revenue DESC;

-- 6. CTE + CASE - Category Segment
WITH category_sales AS (
    SELECT category, SUM(amount) AS revenue, COUNT(*) AS orders_count
    FROM orders GROUP BY category
)
SELECT category, revenue, orders_count,
CASE
    WHEN revenue >= 20000 THEN 'Best Seller'
    ELSE 'Normal Seller'
END AS category_segment
FROM category_sales;