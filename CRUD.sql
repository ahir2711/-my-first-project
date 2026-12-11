-- CRUD.sql

-- C - INSERT - Customer
INSERT INTO customers VALUES (1, 'Rahul', 'Surat');
INSERT INTO customers VALUES (2, 'Priya', 'Ahmedabad');
INSERT INTO customers VALUES (3, 'Amit', 'Surat');

-- C - INSERT - Sale - FK = CustomerID
INSERT INTO sales VALUES ('INV001', 'Laptop', 'Electronics', 1, 45000, 45000, 'Card', 1);
INSERT INTO sales VALUES ('INV002', 'Milk', 'Grocery', 2, 55, 110, 'Cash', 2);
INSERT INTO sales VALUES ('INV003', 'Shirt', 'Clothing', 3, 899, 2697, 'UPI', 1);

-- R - READ
SELECT * FROM customers;
SELECT * FROM sales;

-- R - JOIN - PK + FK thi Jodo
SELECT c.CustomerName AS Name, s.Product AS Item, s.Total AS Amount
FROM sales s JOIN customers c ON s.CustomerID = c.CustomerID;

-- U - UPDATE - WHERE sathe j!
UPDATE customers SET City = 'Vadodara' WHERE CustomerID = 2;
UPDATE sales SET UnitPrice = 60, Total = 120 WHERE InvoiceID = 'INV002';

-- D - DELETE - Safe - Pehla SELECT, Pachi DELETE
-- SELECT * FROM sales WHERE InvoiceID = 'INV003';
DELETE FROM sales WHERE InvoiceID = 'INV003';
