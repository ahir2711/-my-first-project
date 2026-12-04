# frequency.py

# 1. Frequency Counter using get()
words = ["python", "java", "python", "c++", "java", "python", "go"]

frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Frequency:", frequency)
print("Python:", frequency.get("python"))
print("Ruby (not found):", frequency.get("ruby", 0))

# 2. Unique Values
print("\nUnique Words:", list(frequency.keys()))
print("Unique Count:", len(frequency))

marks = [85, 92, 85, 78, 92, 90]
print("Unique Marks:", list(set(marks)))

# 3. Nested Records using keys() and items()
students = {
    "Ahir": {"age": 21, "marks": 85, "city": "Ahmedabad"},
    "Rahul": {"age": 22, "marks": 92, "city": "Surat"},
    "Priya": {"age": 20, "marks": 78, "city": "Rajkot"}
}

print("\n--- Keys ---")
print(list(students.keys()))

print("\n--- Items ---")
for name, details in students.items():
    print(f"{name} -> {details}")

print("\n--- Marks using get() ---")
for name in students.keys():
    print(name, ":", students[name].get("marks"))
