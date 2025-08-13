import datetime

class Transaction:
    def __init__(self, account, transaction_type, amount):
        self.account = account
        self.transaction_type = transaction_type
        self.amount = amount
        self.timestamp = datetime.datetime.now()

    def __str__(self):
        return f"Transaction: {self.timestamp} - {self.account.name} - {self.transaction_type} - {self.amount:.2f}"
