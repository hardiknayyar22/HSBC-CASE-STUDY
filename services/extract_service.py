import pandas as pd
from config.settings import DATA_DIR

def extract_data():
    transactions = pd.read_csv(
        DATA_DIR / "hsbc_raw_transaction.csv",
        dtype={"account_number": "string"}
    )

    print("First five records:")
    print(transactions.head())
    print("\nLast five records:")
    print(transactions.tail())
    print(f"\nTotal number of rows and columns: {transactions.shape}")

    return transactions