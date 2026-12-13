-- ============================================================
-- FILE: aggregates.sql - L3 SQL for Data Science
-- Fashion Freedom Project | BCA Final Year
-- Topics: COUNT, SUM, AVG, GROUP BY, HAVING, NULL Handling
-- ============================================================

-- Q1. COUNT - Total Orders & Customers
SELECT COUNT(*) AS total_orders FROM orders;
SELECT COUNT(DISTINCT customer_id) AS unique_customers FROM orders;
SELECT status, COUNT(*) AS total_orders FROM orders GROUP BY status;

-- Q2. SUM + NULL Handling - Total Revenue
-- COALESCE = NULL ne 0 banavi de
SELECT SUM(quantity * unit_price * (1 - COALESCE(discount, 0))) AS total_revenue
FROM orders WHERE status = 'Completed';

-- Q3. AVG - Average Order Value
SELECT AVG(quantity * unit_price) AS avg_order_value
FROM orders WHERE status = 'Completed';

-- Q4. GROUP BY - Best Region
SELECT region,
  COUNT(order_id) AS total_orders,
  SUM(quantity * unit_price) AS total_revenue,
  AVG(quantity * unit_price) AS avg_order_value
FROM orders WHERE status = 'Completed'
GROUP BY region ORDER BY total_revenue DESC;

-- Q5. GROUP BY + HAVING - Category > 100000
SELECT p.category,
  COUNT(o.order_id) AS total_orders,
  SUM(o.quantity * o.unit_price) AS category_revenue
FROM orders o JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'Completed'
GROUP BY p.category
HAVING SUM(o.quantity * o.unit_price) > 100000
ORDER BY category_revenue DESC;

-- Q6. VIP Customers > 50000
SELECT c.customer_id, c.name, c.city,
  COUNT(o.order_id) AS total_orders,
  SUM(o.quantity * o.unit_price) AS total_spent
FROM customers c JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'Completed'
GROUP BY c.customer_id, c.name, c.city
HAVING SUM(o.quantity * o.unit_price) > 50000
ORDER BY total_spent DESC;

-- Q7. NULL HANDLING
-- 7a. Ketla customer ne email nathi?
SELECT COUNT(*) AS total,
  COUNT(email) AS with_email,
  COUNT(*) - COUNT(email) AS without_email FROM customers;

-- 7b. NULL wada customers
SELECT customer_id, name FROM customers WHERE email IS NULL;

-- 7c. COALESCE - NULL ne default value aapo
SELECT customer_id, name,
  COALESCE(email, 'No Email Provided') AS email_cleaned
FROM customers;

-- 7d. NULLIF - Divide by Zero thi bacho
SELECT product_id,
  SUM(quantity * unit_price) / NULLIF(SUM(quantity), 0) AS avg_price_per_unit
FROM orders GROUP BY product_id;

-- Q8. FINAL - Top 5 Cities
SELECT COALESCE(c.city, 'Unknown') AS city,
  COUNT(o.order_id) AS total_orders,
  SUM(o.quantity * o.unit_price) AS total_revenue,
  AVG(o.quantity * o.unit_price) AS avg_order_value
FROM customers c JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'Completed'
GROUP BY c.city
HAVING COUNT(o.order_id) > 20 AND AVG(o.quantity * o.unit_price) > 1000
ORDER BY total_revenue DESC LIMIT 5;
