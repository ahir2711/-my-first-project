from expense import Expense, total_expenses

e1 = Expense("Pizza", 500, "Food")
e2 = Expense("Petrol", 1200, "Travel")

print(e1.show())
print(e2.show())
print("Expensive?", e2.is_expensive())

all_exp = [e1, e2]
print("Total:", total_expenses(all_exp))