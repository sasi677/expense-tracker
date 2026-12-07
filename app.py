"""Web front end. Run:  python app.py   then open http://127.0.0.1:5000

This file only connects the browser to the existing logic in tracker.py.
"""
from flask import Flask, jsonify, render_template, request
import tracker

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.get("/api/expenses")
def get_expenses():
    items = tracker.list_expenses(request.args.get("category") or None,
                                  request.args.get("month") or None)
    return jsonify(items)


@app.post("/api/expenses")
def create_expense():
    data = request.get_json(silent=True) or {}
    try:
        expense = tracker.add_expense(float(data.get("amount", 0)),
                                      data.get("category", ""),
                                      data.get("note", ""),
                                      data.get("date") or None)
    except (ValueError, TypeError) as err:
        return jsonify({"error": str(err)}), 400
    return jsonify(expense), 201


@app.delete("/api/expenses/<int:expense_id>")
def remove_expense(expense_id):
    if tracker.delete_expense(expense_id):
        return "", 204
    return jsonify({"error": "Expense not found"}), 404


@app.get("/api/summary")
def get_summary():
    total, by_category = tracker.summary(request.args.get("month") or None)
    return jsonify({"total": total, "by_category": by_category})


if __name__ == "__main__":
    app.run(debug=True)
