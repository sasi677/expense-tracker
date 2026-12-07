"""Core logic: add, delete, filter and summarise expenses."""
from datetime import date, datetime
from collections import defaultdict
import storage


def add_expense(amount, category, note="", expense_date=None):
    """Add a new expense and return it."""
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    if not category.strip():
        raise ValueError("Category cannot be empty")

    expense_date = expense_date or date.today().isoformat()
    datetime.strptime(expense_date, "%Y-%m-%d")  # raises ValueError if format is wrong

    expenses = storage.load_expenses()
    new_id = max((e["id"] for e in expenses), default=0) + 1
    expense = {
        "id": new_id,
        "amount": round(amount, 2),
        "category": category.strip().lower(),
        "note": note,
        "date": expense_date,
    }
    expenses.append(expense)
    storage.save_expenses(expenses)
    return expense


def delete_expense(expense_id):
    """Delete an expense by id. Returns True if deleted, False if not found."""
    expenses = storage.load_expenses()
    remaining = [e for e in expenses if e["id"] != expense_id]
    if len(remaining) == len(expenses):
        return False
    storage.save_expenses(remaining)
    return True


def list_expenses(category=None, month=None):
    """Return expenses, optionally filtered by category and/or month (YYYY-MM)."""
    expenses = storage.load_expenses()
    if category:
        expenses = [e for e in expenses if e["category"] == category.lower()]
    if month:
        expenses = [e for e in expenses if e["date"].startswith(month)]
    return sorted(expenses, key=lambda e: e["date"])


def summary(month=None):
    """Return (total, {category: total}) for all expenses or one month."""
    totals = defaultdict(float)
    for e in list_expenses(month=month):
        totals[e["category"]] += e["amount"]
    return round(sum(totals.values()), 2), {k: round(v, 2) for k, v in totals.items()}
