from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]

# Clean old data
db.students.delete_many({})
db.courses.delete_many({})

# 1. Insert Students
db.students.insert_many([
    {"student_id": 1, "student_name": "Rahul", "city": "Bardoli"},
    {"student_id": 2, "student_name": "Priya", "city": "Surat"},
    {"student_id": 3, "student_name": "Amit", "city": "Navsari"},
    {"student_id": 4, "student_name": "Sneha", "city": "Bardoli"},
    {"student_id": 5, "student_name": "Vikram", "city": "Vyara"}
])

# 2. Insert Courses
db.courses.insert_many([
    {"course_id": 101, "student_id": 1, "course_name": "Python"},
    {"course_id": 102, "student_id": 1, "course_name": "SQL"},
    {"course_id": 103, "student_id": 2, "course_name": "Python"},
    {"course_id": 104, "student_id": 6, "course_name": "Java"},
    {"course_id": 105, "student_id": 7, "course_name": "SQL"}
])

print("--- 1. INNER JOIN in MongoDB = $lookup ---")
result = db.students.aggregate([
    {"$lookup": {"from": "courses", "localField": "student_id", "foreignField": "student_id", "as": "my_courses"}},
    {"$match": {"my_courses": {"$ne": []}}}
])
for r in result:
    print(r["student_name"], "->", [c["course_name"] for c in r["my_courses"]])

print("\n--- 2. LEFT JOIN + Missing Match ---")
print("Students with NO Course:")
result2 = db.students.aggregate([
    {"$lookup": {"from": "courses", "localField": "student_id", "foreignField": "student_id", "as": "my_courses"}},
    {"$match": {"my_courses": []}}
])
for r in result2:
    print(r["student_name"])

print("\nDone Sir!")