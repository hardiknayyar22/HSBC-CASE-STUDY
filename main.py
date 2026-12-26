from services.extract_service import extract_data
from services.exploration_service import explore_data
from services.cleanining_service import clean_transactions
from services.transformation_service import transform_transactions
from services.validation_service import validate_transactions
from services.save_service import save_transactions
from services.load_service import load_transactions

raw_transactions = extract_data()

explore_data(raw_transactions, "HSBC Transactions")

cleaned_transactions = clean_transactions(raw_transactions)

print("\nCleaned transactions:")
print(cleaned_transactions)

transformed_transactions = transform_transactions(cleaned_transactions)

print("\nTransformed transactions:")
print(transformed_transactions)

valid_transactions, rejected_transactions = validate_transactions(
    transformed_transactions
)

print("\nValid transactions:")
print(valid_transactions)

print("\nRejected transactions:")
print(rejected_transactions)

cleaned_path, rejected_path = save_transactions(
    valid_transactions,
    rejected_transactions,
)

print(f"\nSaved valid transactions to: {cleaned_path}")
print(f"Saved rejected transactions to: {rejected_path}")

loaded_count = load_transactions(valid_transactions)
print(f"\nLoaded {loaded_count} transactions into customer_transactions.")