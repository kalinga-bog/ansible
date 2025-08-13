import unittest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.account import Account

class TestAccount(unittest.TestCase):
    def test_create_account(self):
        account = Account("Test Account", "Checking", "USD", 100)
        self.assertEqual(account.name, "Test Account")
        self.assertEqual(account.account_type, "Checking")
        self.assertEqual(account.currency, "USD")
        self.assertEqual(account.balance, 100)

    def test_deposit(self):
        account = Account("Test Account", "Checking", "USD", 100)
        account.deposit(50)
        self.assertEqual(account.balance, 150)

    def test_withdraw(self):
        account = Account("Test Account", "Checking", "USD", 100)
        account.withdraw(50)
        self.assertEqual(account.balance, 50)

    def test_withdraw_insufficient_funds(self):
        account = Account("Test Account", "Checking", "USD", 100)
        self.assertFalse(account.withdraw(150))
        self.assertEqual(account.balance, 100)

if __name__ == "__main__":
    unittest.main()
