import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))


import json
from app.service.code_generate_service import generate_code


def main():
    # === Test Input ===
    file_names = [
        "users.csv",
        "transactions.csv",
    ]

    user_input = """
    users.csv contains user_id, age, country columns.
    transactions.csv contains user_id, amount, timestamp.

    Tasks:
    - Remove rows with missing user_id
    - Filter users older than 18
    - Join users with transactions on user_id
    - Aggregate total transaction amount per user

    Output requirements:
    - Save a CSV file with columns: user_id, country, total_amount
    - File name: user_transaction_summary.csv
    """

    print("=== Running code generation ===")

    result = generate_code(
        file_names=file_names,
        user_input=user_input,
    )

    # === Pretty print result ===
    print("\n=== Generated Code ===\n")
    print(result["code"])

    print("\n=== Explanation ===\n")
    print(result["explain"])


if __name__ == "__main__":
    main()
