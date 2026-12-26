import pandas as pd

def transform_transactions(df):
    transformed = df.copy()

    transformed["transaction_amount"] = pd.to_numeric(
        transformed["transaction_amount"]
        .astype("string")
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )

    transformed["transaction_date"] = pd.to_datetime(
        transformed["transaction_date"],
        format="mixed",
        errors="coerce",
    )
    transformed["transaction_year"] = transformed["transaction_date"].dt.year
    transformed["transaction_month"] = transformed["transaction_date"].dt.month

    return transformed


