"""Handles saving and loading expenses to a JSON file."""
import json
import os

DATA_FILE = os.getenv("EXPENSE_FILE", "expenses.json")


def load_expenses():
    """Return the list of saved expenses (empty list if file doesn't exist)."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    """Write the full list of expenses to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)
