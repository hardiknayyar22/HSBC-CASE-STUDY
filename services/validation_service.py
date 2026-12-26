import numpy as np
import pandas as pd


def add_rejection_reason(df, condition, reason):
    condition = condition.fillna(False)
    df.loc[condition, "rejected_reason"] = (
        df.loc[condition, "rejected_reason"] + reason + ";"
    )


def separate_records(df):
    valid_records = df.loc[df["rejected_reason"].eq("")].copy()
    rejected_records = df.loc[df["rejected_reason"].ne("")].copy()

    valid_records = valid_records.drop(columns=["rejected_reason"])

    return valid_records, rejected_records


def reject_duplicates(df, columns, reason):
    valid_rows = df.loc[df["rejected_reason"].eq("")]
    duplicate_indexes = valid_rows.loc[
        valid_rows.duplicated(subset=columns, keep="first")
    ].index

    df.loc[duplicate_indexes, "rejected_reason"] += reason + ";"


def validate_transactions(df):
    df = df.copy()
    df["rejected_reason"] = ""

    valid_transaction_id = df["transaction_id"].astype("string").str.fullmatch(
        r"TXN\d{4}",
        na=False,
    )
    add_rejection_reason(
        df,
        ~valid_transaction_id,
        "Invalid transaction ID",
    )

    valid_customer_id = df["customer_id"].astype("string").str.fullmatch(
        r"CUST\d{4}",
        na=False,
    )
    add_rejection_reason(
        df,
        ~valid_customer_id,
        "Invalid customer ID",
    )

    for column, label in (
        ("customer_name", "customer name"),
        ("branch_name", "branch name"),
    ):
        is_missing = (
            df[column].isna()
            | df[column].astype("string").str.strip().eq("")
        )
        add_rejection_reason(
            df,
            is_missing,
            f"Missing {label}",
        )

    valid_account_number = df["account_number"].astype("string").str.fullmatch(
        r"\d{10}",
        na=False,
    )
    add_rejection_reason(
        df,
        ~valid_account_number,
        "Invalid account number",
    )

    allowed_values = {
        "account_type": {"current", "savings", "loan"},
        "transaction_type": {"debit", "credit", "transfer"},
        "transaction_channel": {"atm", "upi", "online", "branch"},
        "transaction_status": {"success", "pending", "failed"},
    }
    for column, accepted_values in allowed_values.items():
        valid_value = (
            df[column]
            .astype("string")
            .str.strip()
            .str.casefold()
            .isin(accepted_values)
        )
        add_rejection_reason(
            df,
            ~valid_value,
            f"Invalid {column.replace('_', ' ')}",
        )

    amounts = pd.to_numeric(
        df["transaction_amount"]
        .astype("string")
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )
    valid_amount = (
        amounts.notna()
        & np.isfinite(amounts)
        & amounts.gt(0)
    )
    add_rejection_reason(
        df,
        ~valid_amount,
        "Invalid transaction amount",
    )

    transaction_dates = pd.to_datetime(
        df["transaction_date"],
        format="mixed",
        errors="coerce",
    )
    add_rejection_reason(
        df,
        transaction_dates.isna(),
        "Invalid transaction date",
    )

    reject_duplicates(
        df,
        ["transaction_id"],
        "Duplicate transaction ID",
    )

    return separate_records(df)