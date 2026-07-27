import csv
from collections import defaultdict
from pathlib import Path


def load_transactions(file_path):
    """Load transaction records from a CSV file."""
    transactions = []
    path = Path(file_path)

    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transactions.append(
                {
                    "date": row["date"],
                    "category": row["category"],
                    "description": row["description"],
                    "amount": float(row["amount"]),
                }
            )

    return transactions


def calculate_total(transactions):
    """Return the total amount of all transactions."""
    return sum(item["amount"] for item in transactions)


def summarize_by_category(transactions):
    """Return spending totals grouped by category."""
    summary = defaultdict(float)

    for item in transactions:
        summary[item["category"]] += item["amount"]

    return dict(sorted(summary.items()))


def find_largest_transaction(transactions):
    """Return the transaction with the largest amount."""
    if not transactions:
        return None

    return max(transactions, key=lambda item: item["amount"])


def display_report(transactions):
    total = calculate_total(transactions)
    category_summary = summarize_by_category(transactions)
    largest = find_largest_transaction(transactions)

    print("=" * 48)
    print("PERSONAL EXPENSE REPORT")
    print("=" * 48)
    print(f"Number of transactions: {len(transactions)}")
    print(f"Total expenses: ${total:.2f}")
    print()
    print("Expenses by category:")

    for category, amount in category_summary.items():
        print(f"- {category}: ${amount:.2f}")

    if largest is not None:
        print()
        print(
            "Largest transaction: "
            f"{largest['description']} (${largest['amount']:.2f})"
        )


def main():
    transactions = load_transactions("data/transactions.csv")
    display_report(transactions)


if __name__ == "__main__":
    main()
