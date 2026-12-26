import pandas as pd

def clean_spaces(df):
    df = df.copy()

    for column in df.columns:
        df[column] = df[column].map(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    return df

def clean_transactions(df):
    df = clean_spaces(df)

    text_columns = [
        "transaction_id",
        "customer_id",
        "customer_name",
        "account_number",
        "branch_name",
        "account_type",
        "transaction_type",
        "transaction_channel",
        "transaction_status"
    ]

    for column in text_columns:
        if column in df.columns:
            df[column] = df[column].astype("string").str.strip()

    if "transaction_id" in df.columns:
        df["transaction_id"] = df["transaction_id"].str.upper()

    if "customer_id" in df.columns:
        df["customer_id"] = df["customer_id"].str.upper()

    if "customer_name" in df.columns:
        df["customer_name"] = df["customer_name"].str.title()

    if "branch_name" in df.columns:
        df["branch_name"] = df["branch_name"].str.title()

    if "account_type" in df.columns:
        df["account_type"] = df["account_type"].str.title()

    if "transaction_type" in df.columns:
        df["transaction_type"] = df["transaction_type"].str.title()

    if "transaction_channel" in df.columns:
        channel_values = {
            "atm": "ATM",
            "upi": "UPI",
            "online": "Online",
            "branch": "Branch"
        }
        df["transaction_channel"] = df["transaction_channel"].map(
            lambda value: channel_values.get(value.casefold(), value)
            if isinstance(value, str)
            else value
        )

    if "transaction_status" in df.columns:
        df["transaction_status"] = df["transaction_status"].str.title()

    if "transaction_amount" in df.columns:
        df["transaction_amount"] = (
            df["transaction_amount"]
            .astype("string")
            .str.replace(",", "", regex=False)
            .str.strip()
        )

    return df