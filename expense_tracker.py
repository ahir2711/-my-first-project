# expense_tracker.py - M1 + Save Feature
import json
import os

CATEGORIES = ["Food", "Travel", "Study", "Shopping", "Other"]
FILE = "expenses.json"

# 1. Start ma file mathi load karo
if os.path.exists(FILE):
    with open(FILE) as f:
        expenses = json.load(f)
else:
    expenses = []

def save():
    with open(FILE, "w") as f:
        json.dump(expenses, f)

def add_expense(amount, category, note=""):
    if amount <= 0:
        return "Error: Amount > 0 hovo joiye!"
    if category not in CATEGORIES:
        return f"Error: Category {CATEGORIES} mathi ek hovi joiye!"
    if not note:
        note = "No note"
    expenses.append({"amount": amount, "category": category, "note": note})
    save()  # <-- Ahi save thay che!
    return f"Added: Rs.{amount} - {category} - {note}"

def total_expenses():
    return sum(e["amount"] for e in expenses)

def total_by_category():
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals

def show_expenses():
    if not expenses:
        print("No expenses yet!")
        return
    print("\n--- All Expenses ---")
    for i, e in enumerate(expenses, 1):
        print(f"{i}. Rs.{e['amount']} | {e['category']} | {e['note']}")

def show_summary():
    print(f"\nTotal Spent: Rs.{total_expenses()}")
    print("By Category:")
    for cat, total in total_by_category().items():
        print(f"  {cat}: Rs.{total}")

def main():
    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add Expense")
        print("2. Show All")
        print("3. Show Summary")
        print("4. Exit")
        choice = input("Choice: ")

        if choice == "1":
            try:
                amount = float(input("Amount: Rs. "))
                print("Categories:", CATEGORIES)
                category = input("Category: ").capitalize()
                note = input("Note: ")
                print(add_expense(amount, category, note))
            except ValueError:
                print("Error: Amount number ma lakho!")
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Bye! 👋")
            break
        else:
            print("Invalid choice! 1-4 vache pasand karo.")

if __name__ == "__main__":
    main()