import json
import os
import tempfile
import unittest

from expense_tracker import find_expense, load_expenses, next_id, save_expenses, search_expenses


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.temp_dir.name, "expenses.json")
        self.expenses = [
            {"id": 1, "date": "2026-12-01", "category": "Food", "description": "Lunch", "amount": 6.75},
            {"id": 2, "date": "2026-12-02", "category": "Transport", "description": "Bus fare", "amount": 2.20},
            {"id": 3, "date": "2026-12-03", "category": "Food", "description": "Coffee with friends", "amount": 3.80},
        ]

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_next_id(self):
        self.assertEqual(next_id([]), 1)
        self.assertEqual(next_id(self.expenses), 4)

    def test_find_expense(self):
        self.assertEqual(find_expense(self.expenses, 2)["description"], "Bus fare")
        self.assertIsNone(find_expense(self.expenses, 99))

    def test_search_expenses(self):
        self.assertEqual(len(search_expenses(self.expenses, "coffee")), 1)
        self.assertEqual(len(search_expenses(self.expenses, "food")), 2)
        self.assertEqual(len(search_expenses(self.expenses, "nothing")), 0)

    def test_save_and_load(self):
        save_expenses(self.expenses, self.data_file)
        self.assertEqual(load_expenses(self.data_file), self.expenses)

    def test_missing_file(self):
        self.assertEqual(load_expenses(self.data_file), [])

    def test_bad_json(self):
        with open(self.data_file, "w", encoding="utf-8") as file:
            file.write("not json")
        self.assertEqual(load_expenses(self.data_file), [])


if __name__ == "__main__":
    unittest.main()
