import pandas as pd

from config.database import engine


def load_transactions(transactions: pd.DataFrame) -> int:
    if transactions.empty:
        return 0

    with engine.begin() as connection:
        transactions.to_sql(
            "customer_transactions",
            con=connection,
            if_exists="append",
            index=False,
        )

    return len(transactions)