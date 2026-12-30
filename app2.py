# app2.py - MongoDB Version of CTE + CASE
from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]

db.customers.delete_many({})
db.orders.delete_many({})

db.customers.insert_many([
    {"customer_id": 1, "customer_name": "Rahul", "city": "Bardoli", "age": 21},
    {"customer_id": 2, "customer_name": "Priya", "city": "Surat", "age": 24},
    {"customer_id": 3, "customer_name": "Amit", "city": "Navsari", "age": 28},
    {"customer_id": 4, "customer_name": "Sneha", "city": "Bardoli", "age": 19},
    {"customer_id": 5, "customer_name": "Vikram", "city": "Vyara", "age": 32}
])

db.orders.insert_many([
    {"order_id": 101, "customer_id": 1, "product": "Laptop", "category": "Electronics", "amount": 45000},
    {"order_id": 102, "customer_id": 1, "product": "Mouse", "category": "Electronics", "amount": 800},
    {"order_id": 103, "customer_id": 2, "product": "Shirt", "category": "Fashion", "amount": 1200},
    {"order_id": 104, "customer_id": 2, "product": "Shoes", "category": "Fashion", "amount": 2500},
    {"order_id": 105, "customer_id": 3, "product": "Book", "category": "Education", "amount": 500},
    {"order_id": 106, "customer_id": 4, "product": "Phone", "category": "Electronics", "amount": 15000},
    {"order_id": 107, "customer_id": 5, "product": "Watch", "category": "Fashion", "amount": 5000}
])

print("--- CTE + CASE - Customer Segment ---")
result = db.orders.aggregate([
    {"$group": {"_id": "$customer_id", "total_spent": {"$sum": "$amount"}, "total_orders": {"$sum": 1}}},
    {"$lookup": {"from": "customers", "localField": "_id", "foreignField": "customer_id", "as": "cust"}},
    {"$unwind": "$cust"},
    {"$addFields": {"customer_segment": {"$switch": {"branches": [
        {"case": {"$gte": ["$total_spent", 20000]}, "then": "VIP Customer"},
        {"case": {"$gte": ["$total_spent", 5000]}, "then": "Regular Customer"}
    ], "default": "New Customer"}}}},
    {"$project": {"_id": 0, "name": "$cust.customer_name", "city": "$cust.city", "total_spent": 1, "total_orders": 1, "customer_segment": 1}},
    {"$sort": {"total_spent": -1}}
])
for r in result:
    print(r)