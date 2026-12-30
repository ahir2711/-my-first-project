-- schema.sql

DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS customers;

-- customers - PK = CustomerID
CREATE TABLE customers (
    CustomerID INTEGER PRIMARY KEY,
    CustomerName TEXT,
    City TEXT
);

-- sales - PK = InvoiceID, FK = CustomerID
CREATE TABLE sales (
    InvoiceID TEXT PRIMARY KEY,
    Product TEXT,
    Category TEXT,
    Quantity INTEGER,
    UnitPrice REAL,
    Total REAL,
    PaymentMethod TEXT,
    CustomerID INTEGER,
    FOREIGN KEY (CustomerID) REFERENCES customers(CustomerID)
);
