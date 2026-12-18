"""Personal Expense Tracker - a simple console application."""

import json
import os
from datetime import datetime


DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")
CATEGORIES = ["Food", "Transport", "Study", "Bills", "Other"]


def load_expenses(file_name=DATA_FILE):
    if not os.path.exists(file_name):
        return []
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        print("Could not load expenses.json. Starting with no expenses.")
        return []


def save_expenses(expenses, file_name=DATA_FILE):
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def next_id(expenses):
    if not expenses:
        return 1
    return max(expense["id"] for expense in expenses) + 1


def find_expense(expenses, expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    return None


def search_expenses(expenses, keyword):
    keyword = keyword.lower()
    results = []
    for expense in expenses:
        if keyword in expense["description"].lower() or keyword in expense["category"].lower():
            results.append(expense)
    return results


def print_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print()
    print(f"{'ID':<4} {'Date':<10} {'Category':<10} {'Description':<30} {'Amount':>8}")
    print("-" * 68)
    for expense in sorted(expenses, key=lambda item: item["date"]):
        print(
            f"{expense['id']:<4} {expense['date']:<10} {expense['category']:<10} "
            f"{expense['description']:<30} £{expense['amount']:>7.2f}"
        )
    print("-" * 68)
    print(f"Total: £{sum(expense['amount'] for expense in expenses):.2f}")


def read_date():
    while True:
        text = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Please enter a valid date, for example 2026-12-01.")


def read_category():
    print("Categories:", ", ".join(CATEGORIES))
    while True:
        text = input("Category: ").strip().title()
        if text in CATEGORIES:
            return text
        print("Please choose one of the categories listed above.")


def read_description():
    while True:
        text = input("Description: ").strip()
        if text:
            return text
        print("Description cannot be empty.")


def read_amount(current=None):
    while True:
        hint = f" [{current}]" if current is not None else ""
        text = input(f"Amount in £{hint}: ").strip()
        if current is not None and not text:
            return current
        try:
            amount = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if amount <= 0:
            print("Amount must be greater than 0.")
        else:
            return round(amount, 2)


def read_id():
    while True:
        text = input("Expense ID: ").strip()
        try:
            return int(text)
        except ValueError:
            print("Please enter a number.")


def add_expense(expenses):
    print("\nAdd expense")
    date = read_date()
    category = read_category()
    description = read_description()
    amount = read_amount()
    expense = {
        "id": next_id(expenses),
        "date": date,
        "category": category,
        "description": description,
        "amount": amount,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Expense {expense['id']} added.")


def view_expenses(expenses):
    print("\nExpenses")
    print_expenses(expenses)


def search_menu(expenses):
    print("\nSearch expenses")
    keyword = input("Search description or category: ").strip()
    print_expenses(search_expenses(expenses, keyword))


def edit_expense(expenses):
    print("\nEdit expense")
    expense_id = read_id()
    expense = find_expense(expenses, expense_id)
    if expense is None:
        print("Expense not found.")
        return

    print_expenses([expense])
    new_description = input("New description: ").strip()
    if new_description:
        expense["description"] = new_description
    expense["amount"] = read_amount(expense["amount"])
    save_expenses(expenses)
    print("Expense updated.")


def delete_expense(expenses):
    print("\nDelete expense")
    expense_id = read_id()
    expense = find_expense(expenses, expense_id)
    if expense is None:
        print("Expense not found.")
        return

    print_expenses([expense])
    answer = input("Delete this expense? (y/n): ").strip().lower()
    if answer == "y":
        expenses.remove(expense)
        save_expenses(expenses)
        print("Expense deleted.")
    else:
        print("Delete cancelled.")


def main():
    expenses = load_expenses()

    while True:
        print("\n" + "=" * 34)
        print("     Personal Expense Tracker")
        print("=" * 34)
        print("1. Add expense")
        print("2. View expenses")
        print("3. Search expenses")
        print("4. Edit expense")
        print("5. Delete expense")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            search_menu(expenses)
        elif choice == "4":
            edit_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Please enter a number from 0 to 5.")


if __name__ == "__main__":
    main()
