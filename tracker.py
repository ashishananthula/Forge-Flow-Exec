import argparse
import json
import os

FILE_NAME = 'expenses.json'

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    with open(FILE_NAME, 'w') as f:
        json.dump(expenses, f, indent=4)

def add_expense(amount, category, description):
    if amount <= 0:
        raise ValueError("Amount must be a positive number.")
    expenses = load_expenses()
    expenses.append({"amount": amount, "category": category, "description": description})
    save_expenses(expenses)
    print(f"Added: {amount} to {category}")

def show_summary():
    expenses = load_expenses()
    summary = {}
    for e in expenses:
        summary[e['category']] = summary.get(e['category'], 0) + e['amount']
    for cat, total in summary.items():
        print(f"{cat}: {total:.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Expense Tracker")
    subparsers = parser.add_subparsers(dest="command")
    
    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("amount", type=float, help="Amount of the expense")
    add_parser.add_argument("category", type=str, help="Category of the expense")
    add_parser.add_argument("description", type=str, help="Description of the expense")
    
    subparsers.add_parser("summary", help="Show summary of expenses by category")
    
    args = parser.parse_args()
    if args.command == "add":
        try:
            add_expense(args.amount, args.category, args.description)
        except ValueError as e:
            print(f"Error: {e}")
    elif args.command == "summary":
        show_summary()
    else:
        parser.print_help()