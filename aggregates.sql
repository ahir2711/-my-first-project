-- L3 Aggregates - SQL Version
SELECT region, COUNT(*) AS total_orders,
SUM(quantity * unit_price) AS total_revenue
FROM orders GROUP BY region;