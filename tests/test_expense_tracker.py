import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from expense_tracker import calculate_total
from expense_tracker import find_largest_transaction
from expense_tracker import summarize_by_category


class ExpenseTrackerTests(unittest.TestCase):

    def setUp(self):
        self.transactions = [
            {
                "date": "2026-07-01",
                "category": "Food",
                "description": "Lunch",
                "amount": 8.50,
            },
            {
                "date": "2026-07-02",
                "category": "Transport",
                "description": "Bus",
                "amount": 3.00,
            },
            {
                "date": "2026-07-03",
                "category": "Food",
                "description": "Dinner",
                "amount": 12.50,
            },
        ]

    def test_calculate_total(self):
        self.assertEqual(calculate_total(self.transactions), 24.00)

    def test_summarize_by_category(self):
        summary = summarize_by_category(self.transactions)

        self.assertEqual(summary["Food"], 21.00)
        self.assertEqual(summary["Transport"], 3.00)

    def test_find_largest_transaction(self):
        largest = find_largest_transaction(self.transactions)

        self.assertEqual(largest["description"], "Dinner")
        self.assertEqual(largest["amount"], 12.50)

    def test_empty_transaction_list(self):
        self.assertEqual(calculate_total([]), 0)
        self.assertEqual(summarize_by_category([]), {})
        self.assertIsNone(find_largest_transaction([]))


if __name__ == "__main__":
    unittest.main()
