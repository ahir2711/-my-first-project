class Expense:
    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category

    def show(self):
        return f"{self.title} - Rs.{self.amount} - {self.category}"

    def is_expensive(self):
        if self.amount > 1000:
            return True
        return False