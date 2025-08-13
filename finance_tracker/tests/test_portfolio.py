import unittest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.account import Account
from src.portfolio import Portfolio

class TestPortfolio(unittest.TestCase):
    def setUp(self):
        self.portfolio = Portfolio()
        self.account = Account("Test Account", "Checking", "USD", 100)
        self.portfolio.add_account(self.account)

    def test_add_account(self):
        self.assertEqual(len(self.portfolio.accounts), 1)
        self.assertEqual(self.portfolio.get_account("Test Account"), self.account)

    def test_add_duplicate_account(self):
        new_account = Account("Test Account", "Saving", "CAD", 50)
        self.assertFalse(self.portfolio.add_account(new_account))
        self.assertEqual(len(self.portfolio.accounts), 1)

    def test_add_transaction(self):
        self.portfolio.add_transaction("Test Account", "credit", 50)
        self.assertEqual(self.account.balance, 150)
        self.assertEqual(len(self.portfolio.transactions), 1)

    def test_add_transaction_invalid_account(self):
        self.assertFalse(self.portfolio.add_transaction("Invalid Account", "credit", 50))
        self.assertEqual(len(self.portfolio.transactions), 0)

if __name__ == "__main__":
    unittest.main()
