import pandas as pd

def explore_data(df, dataset_name):
    print("\nDataset:", dataset_name)

    print("\nTop 5 records:")
    print(df.head())

    print("\nLast 5 records:")
    print(df.tail())

    rows, columns = df.shape
    print(f"\nRows: {rows}, Columns: {columns}")

    print("\nDataFrame info:")
    df.info()

    print("\nDescriptive statistics:")
    print(df.describe(include="all"))

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nMissing values per column:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum()}")

    if "transaction_id" in df.columns:
        duplicate_ids = df["transaction_id"].duplicated(keep="first")
        print(f"\nDuplicate transaction IDs: {duplicate_ids.sum()}")
        print(df.loc[duplicate_ids, "transaction_id"])

    for column in df.columns:
        print(f"\nUnique values: {column}")
        print(df[column].unique())

    print("\nUnique value count:")
    print(df.nunique(dropna=False))

    if "transaction_amount" in df.columns:
        amounts = pd.to_numeric(
            df["transaction_amount"]
            .astype("string")
            .str.replace(",", "", regex=False),
            errors="coerce"
        )
        print("\nTransaction amount statistics after numeric conversion:")
        print(amounts.describe())