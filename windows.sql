-- ==========================================
-- File: windows.sql
-- Topic: ROW_NUMBER, RANK, Running Totals
-- Window Functions
-- ==========================================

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
(107, 5, 'Watch', 'Fashion', 5000, '2026-11-08'),
(108, 4, 'Headphone', 'Electronics', 2000, '2026-11-12');

-- 1. ROW_NUMBER - Dar ek row ne number aapvo
SELECT 
    order_id, product, category, amount,
    ROW_NUMBER() OVER (ORDER BY amount DESC) AS row_num
FROM orders;

-- 2. ROW_NUMBER + PARTITION BY - Category wise Number
SELECT 
    product, category, amount,
    ROW_NUMBER() OVER (PARTITION BY category ORDER BY amount DESC) AS rank_in_category
FROM orders;

-- 3. RANK - Same amount hoy to same Rank, pachi gap aavse
SELECT 
    product, amount,
    RANK() OVER (ORDER BY amount DESC) AS rank_no
FROM orders;

-- 4. DENSE_RANK - Same amount hoy to same Rank, gap nahi aave
SELECT 
    product, amount,
    DENSE_RANK() OVER (ORDER BY amount DESC) AS dense_rank_no
FROM orders;

-- 5. ROW_NUMBER vs RANK vs DENSE_RANK - Ek sathe Compare
SELECT 
    product, amount,
    ROW_NUMBER() OVER (ORDER BY amount DESC) AS row_num,
    RANK() OVER (ORDER BY amount DESC) AS rank_no,
    DENSE_RANK() OVER (ORDER BY amount DESC) AS dense_rank_no
FROM orders;

-- 6. RUNNING TOTAL - Cumulative Sum
SELECT 
    order_id, order_date, product, amount,
    SUM(amount) OVER (ORDER BY order_date) AS running_total
FROM orders;

-- 7. RUNNING TOTAL - Category Wise
SELECT 
    order_id, category, product, amount,
    SUM(amount) OVER (PARTITION BY category ORDER BY order_date) AS category_running_total
FROM orders;

-- 8. TOP 1 Product Per Category - Business Question
WITH ranked AS (
    SELECT product, category, amount,
    ROW_NUMBER() OVER (PARTITION BY category ORDER BY amount DESC) AS rn
    FROM orders
)
SELECT product, category, amount FROM ranked WHERE rn = 1;

-- 9. LAG - Pela order sathe Compare
SELECT 
    order_id, order_date, amount,
    LAG(amount) OVER (ORDER BY order_date) AS prev_amount,
    amount - LAG(amount) OVER (ORDER BY order_date) AS difference
FROM orders;

-- 10. LEAD - Pachi na order sathe Compare
SELECT 
    order_id, order_date, amount,
    LEAD(amount) OVER (ORDER BY order_date) AS next_amount
FROM orders;