# functions.py - 12 Practice Problems

# 1. for + range
def print_1_to_10():
    for i in range(1, 11):
        print(i)

# 2. while loop
def count_down(n):
    while n > 0:
        print(n)
        n -= 1

# 3. for + break
def find_first_even(numbers):
    for num in numbers:
        if num % 2 == 0:
            return num
    return None

# 4. for + continue
def print_odds(numbers):
    for num in numbers:
        if num % 2 == 0:
            continue
        print(num)

# 5. Function with Arguments
def greet(name):
    return f"Hello, {name}!"

# 6. Function with Default Argument
def greet_city(name, city="Ahmedabad"):
    return f"{name} from {city}"

# 7. Function with Multiple Arguments + return
def add(a, b):
    return a + b

# 8. Function with *args
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

# 9. range with step
def even_numbers(n):
    result = []
    for i in range(0, n, 2):
        result.append(i)
    return result

# 10. while + break
def search_number(numbers, target):
    i = 0
    while i < len(numbers):
        if numbers[i] == target:
            return i
        i += 1
    return -1

# 11. Nested Function
def calculator(a, b):
    def multiply():
        return a * b
    return multiply() + add(a, b)

# 12. Function returning Multiple Values
def min_max(numbers):
    return min(numbers), max(numbers)

# --- TESTING with Assertions ---
print("Testing...")
assert add(2, 3) == 5
assert greet("Ahir") == "Hello, Ahir!"
assert greet_city("Ahir") == "Ahir from Ahmedabad"
assert greet_city("Rahul", "Surat") == "Rahul from Surat"
assert sum_all(1, 2, 3, 4) == 10
assert sum_all() == 0
assert find_first_even([1, 3, 4, 5]) == 4
assert find_first_even([1, 3]) is None
assert even_numbers(10) == [0, 2, 4, 6, 8]
assert search_number([10, 20, 30], 20) == 1
assert search_number([10, 20], 99) == -1
assert calculator(2, 3) == 11  # 6 + 5
assert min_max([5, 1, 9]) == (1, 9)

print("All 12 Tests Passed! ✅")

# Demo Run
print("\n--- Demo ---")
print_1_to_10()
count_down(3)
print_odds([1, 2, 3, 4, 5])
print(greet("Ahir"))