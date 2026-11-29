# calculator.py - Simple & Easy

print("=== CALCULATOR ===")
name = input("Enter your name: ")
print("Hello", name)

# 1. BMI
print("\n--- 1. BMI ---")
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))
bmi = weight / (height * height)
print("Your BMI is:", bmi)

if bmi < 18.5:
    print("You are underweight.")
elif bmi < 25:
    print("You are perfectly fit!")
else:
    print("You should do some exercise.")

# 2. Age Check - bool + comparison
print("\n--- 2. Age Check ---")
age = int(input("Enter your age: "))
is_adult = age >= 18
print("Are you an adult?", is_adult)

# 3. Kg to Pounds
print("\n--- 3. Kg to Pounds ---")
kg = float(input("Enter Kg: "))
print("Pounds:", kg * 2.20462)

# 4. Km to Miles
print("\n--- 4. Km to Miles ---")
km = float(input("Enter Km: "))
print("Miles:", km * 0.621371)

# 5. Celsius to Fahrenheit
print("\n--- 5. Celsius to Fahrenheit ---")
c = float(input("Enter Celsius: "))
print("Fahrenheit:", (c * 9/5) + 32)

# 6. Meter to Feet
print("\n--- 6. Meter to Feet ---")
meter = float(input("Enter Meter: "))
print("Feet:", meter * 3.28)

# 7. Rupees to Dollar
print("\n--- 7. Rupees to Dollar ---")
rs = float(input("Enter Rupees: "))
print("Dollar:", rs / 88)

# 8. Hours to Minutes
print("\n--- 8. Hours to Minutes ---")
hours = float(input("Enter Hours: "))
print("Minutes:", hours * 60)

print("\nThank you", name, "Bye Bye!")