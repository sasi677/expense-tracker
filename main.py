"""Command-line interface. Run:  python main.py --help"""
import argparse
import tracker


def print_table(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print(f"{'ID':<4} {'Date':<12} {'Category':<12} {'Amount':>10}  Note")
    print("-" * 55)
    for e in expenses:
        print(f"{e['id']:<4} {e['date']:<12} {e['category']:<12} {e['amount']:>10.2f}  {e['note']}")


def main():
    parser = argparse.ArgumentParser(description="Simple Expense Tracker")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Add an expense")
    add.add_argument("amount", type=float)
    add.add_argument("category")
    add.add_argument("--note", default="")
    add.add_argument("--date", help="YYYY-MM-DD (default: today)")

    ls = sub.add_parser("list", help="List expenses")
    ls.add_argument("--category")
    ls.add_argument("--month", help="YYYY-MM")

    rm = sub.add_parser("delete", help="Delete an expense by ID")
    rm.add_argument("id", type=int)

    sm = sub.add_parser("summary", help="Show totals per category")
    sm.add_argument("--month", help="YYYY-MM")

    args = parser.parse_args()

    try:
        if args.command == "add":
            e = tracker.add_expense(args.amount, args.category, args.note, args.date)
            print(f"Added #{e['id']}: {e['amount']:.2f} on {e['category']}")
        elif args.command == "list":
            print_table(tracker.list_expenses(args.category, args.month))
        elif args.command == "delete":
            print("Deleted." if tracker.delete_expense(args.id) else "Expense not found.")
        elif args.command == "summary":
            total, by_cat = tracker.summary(args.month)
            for cat, amt in sorted(by_cat.items(), key=lambda x: -x[1]):
                print(f"{cat:<12} {amt:>10.2f}")
            print("-" * 23)
            print(f"{'TOTAL':<12} {total:>10.2f}")
    except ValueError as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
