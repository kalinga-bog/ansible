import pandas as pd

def export_to_excel(portfolio, filename):
    accounts_data = []
    for account in portfolio.get_all_accounts():
        accounts_data.append({
            "Name": account.name,
            "Type": account.account_type,
            "Currency": account.currency,
            "Balance": account.balance
        })

    transactions_data = []
    for transaction in portfolio.transactions:
        transactions_data.append({
            "Timestamp": transaction.timestamp,
            "Account": transaction.account.name,
            "Type": transaction.transaction_type,
            "Amount": transaction.amount
        })

    accounts_df = pd.DataFrame(accounts_data)
    transactions_df = pd.DataFrame(transactions_data)

    with pd.ExcelWriter(filename) as writer:
        accounts_df.to_excel(writer, sheet_name="Accounts", index=False)
        transactions_df.to_excel(writer, sheet_name="Transactions", index=False)
