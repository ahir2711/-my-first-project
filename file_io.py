# Day 7 - File IO with CSV / JSON / Text

import csv
import json

# 1. TEXT FILE - Lakhvu
def write_text():
    with open("notes.txt", "w") as file:
        file.write("Hello, I am learning Python!\n")
        file.write("Day 7 - File Handling\n")
    print("Text file lakhai gai!")

# 2. TEXT FILE - Vanchvu
def read_text():
    try:
        with open("notes.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("Error: notes.txt malti nathi!")

# 3. CSV FILE - Lakhvu
def write_csv():
    with open("sample.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Age", "City"])
        writer.writerow(["Rahul", 20, "Ahmedabad"])
        writer.writerow(["Priya", 22, "Surat"])
    print("CSV lakhai gai!")

# 4. CSV FILE - Vanchvu
def read_csv():
    try:
        with open("sample.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("Error: sample.csv malti nathi!")

# 5. JSON FILE - Lakhvu
def write_json():
    data = {"name": "Rahul", "age": 20, "skills": ["Python", "GitHub"]}
    with open("sample.json", "w") as file:
        json.dump(data, file, indent=4)
    print("JSON lakhai gai!")

# 6. JSON FILE - Vanchvu
def read_json():
    try:
        with open("sample.json", "r") as file:
            data = json.load(file)
            print(data)
    except FileNotFoundError:
        print("Error: sample.json malti nathi!")
    except json.JSONDecodeError:
        print("Error: JSON kharab che!")

# Badha function chalavo
write_text()
read_text()
write_csv()
read_csv()
write_json()
read_json()