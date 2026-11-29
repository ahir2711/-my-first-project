# strings_conditions.py
# Requirements: slicing, strip, split, f-strings, if/elif/else, boolean operators

print("=== STRING + NUMBER CLASSIFIER ===")

# 1. STRIP - extra space remove karse
name = input("Enter your full name: ").strip()

# 2. SPLIT - naam ne tukda ma todse
parts = name.split()

# 3. SLICING - pehla 3 akshar
short_name = name[0:3]

print(f"Hello {parts[0]}")
print(f"Your name starts with: {short_name}")
print(f"Your full name is: {name}")
print(f"Total words in name: {len(parts)}")

# 4. CLASSIFY A NUMERICAL INPUT
print("\n=== NUMBER CLASSIFIER ===")
number = int(input("Enter any number: "))

# if / elif / else + boolean operators (and, or)
if number == 0:
    print(f"{number} is Zero")
elif number > 0 and number % 2 == 0:
    print(f"{number} is Positive and Even")
elif number > 0 and number % 2 != 0:
    print(f"{number} is Positive and Odd")
elif number < 0 and number % 2 == 0:
    print(f"{number} is Negative and Even")
elif number < 0 and number % 2 != 0:
    print(f"{number} is Negative and Odd")
else:
    print("Invalid number")

# 5. MARKS - User enters marks, Total calculate thase
print("\n=== MARKS CALCULATOR ===")
total = 0

for i in range(1, 6):
    mark = int(input(f"Enter marks of Subject {i}: "))
    total = total + mark

average = total / 5

print(f"Total Marks: {total} / 500")
print(f"Average Marks: {average}")

# if / elif / else + boolean operator (and)
if average >= 90 and average <= 100:
    print(f"Grade: A+ Excellent!")
elif average >= 75 and average < 90:
    print(f"Grade: A Very Good!")
elif average >= 60 and average < 75:
    print(f"Grade: B Good!")
elif average >= 35 and average < 60:
    print(f"Grade: C Pass!")
elif average >= 0 and average < 35:
    print(f"Grade: Fail!")
else:
    print("Invalid marks!")

print("\nThank you!")