def total_expenses(expenses):
    total = 0
    for e in expenses:
        total += e.amount
    return total