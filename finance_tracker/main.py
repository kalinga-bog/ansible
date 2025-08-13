from src.account import Account
from src.portfolio import Portfolio
from src.utils import export_to_excel

def main():
    portfolio = Portfolio()

    while True:
        print("\n--- Personal Finance Tracker ---")
        print("1. Create a new account")
        print("2. Add a transaction")
        print("3. View all accounts")
        print("4. Export to Excel")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter account name: ")
            account_type = input("Enter account type (e.g., Checking, Saving, TFSA, RRSP, GIC): ")
            currency = input("Enter currency (e.g., USD, CAD): ")
            initial_balance = float(input("Enter initial balance: "))
            account = Account(name, account_type, currency, initial_balance)
            portfolio.add_account(account)
            print("Account created successfully!")

        elif choice == "2":
            account_name = input("Enter account name: ")
            transaction_type = input("Enter transaction type (credit/debit): ")
            amount = float(input("Enter amount: "))
            if portfolio.add_transaction(account_name, transaction_type, amount):
                print("Transaction added successfully!")
            else:
                print("Transaction failed. Please check account name and details.")

        elif choice == "3":
            print("\n--- Accounts ---")
            print(portfolio)

        elif choice == "4":
            filename = "portfolio.xlsx"
            export_to_excel(portfolio, filename)
            print(f"Portfolio exported to {filename}")

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
