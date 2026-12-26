from pathlib import Path

import pandas as pd

from config.settings import CLEANED_DIR, REJECTED_DIR


def save_transactions(
    valid_transactions: pd.DataFrame,
    rejected_transactions: pd.DataFrame,
) -> tuple[Path, Path]:
    CLEANED_DIR.mkdir(parents=True, exist_ok=True)
    REJECTED_DIR.mkdir(parents=True, exist_ok=True)

    cleaned_path = CLEANED_DIR / "hsbc_cleaned_transactions.csv"
    rejected_path = REJECTED_DIR / "hsbc_rejected_transactions.csv"

    valid_transactions.to_csv(cleaned_path, index=False)
    rejected_transactions.to_csv(rejected_path, index=False)

    return cleaned_path, rejected_path