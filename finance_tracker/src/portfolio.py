from .account import Account
from .transaction import Transaction

class Portfolio:
    def __init__(self):
        self.accounts = {}
        self.transactions = []

    def add_account(self, account):
        if account.name not in self.accounts:
            self.accounts[account.name] = account
            return True
        return False

    def add_transaction(self, account_name, transaction_type, amount):
        account = self.get_account(account_name)
        if not account:
            return False

        if transaction_type == "credit":
            account.deposit(amount)
        elif transaction_type == "debit":
            account.withdraw(amount)
        else:
            return False

        transaction = Transaction(account, transaction_type, amount)
        self.transactions.append(transaction)
        return True

    def get_account(self, account_name):
        return self.accounts.get(account_name)

    def get_all_accounts(self):
        return list(self.accounts.values())

    def __str__(self):
        return "\n".join(str(account) for account in self.get_all_accounts())
