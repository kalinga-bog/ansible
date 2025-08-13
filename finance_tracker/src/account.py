class Account:
    def __init__(self, name, account_type, currency, initial_balance=0):
        self.name = name
        self.account_type = account_type
        self.currency = currency
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def __str__(self):
        return f"Account: {self.name} ({self.account_type}) - {self.currency} {self.balance:.2f}"
