import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import messagebox


DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            data = json.load(f)
            return data.get("transactions", [])
        except json.JSONDecodeError:
            return []

def save_data(transactions):
    data = {"transactions": transactions}
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

transactions = []  # will be loaded in run_gui()

def run_gui():
    global transactions
    transactions = load_data()

    # --- create main window ---
    root = tk.Tk()
    root.title("Personal Finance Tracker")

    # --- labels + entry fields ---
    tk.Label(root, text="Date (YYYY-MM-DD, empty = today):").grid(row=0, column=0, sticky="w")
    date_entry = tk.Entry(root)
    date_entry.grid(row=0, column=1)

    tk.Label(root, text="Amount:").grid(row=1, column=0, sticky="w")
    amount_entry = tk.Entry(root)
    amount_entry.grid(row=1, column=1)

    tk.Label(root, text="Type (income/expense):").grid(row=2, column=0, sticky="w")
    type_entry = tk.Entry(root)
    type_entry.grid(row=2, column=1)

    tk.Label(root, text="Category:").grid(row=3, column=0, sticky="w")
    category_entry = tk.Entry(root)
    category_entry.grid(row=3, column=1)

    tk.Label(root, text="Description:").grid(row=4, column=0, sticky="w")
    desc_entry = tk.Entry(root)
    desc_entry.grid(row=4, column=1)

    def on_add_click():
        from datetime import datetime

        date_str = date_entry.get().strip()
        if not date_str:
            date_str = datetime.today().strftime("%Y-%m-%d")

        amount_str = amount_entry.get().strip()
        try:
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a number.")
            return

        tx_type = type_entry.get().strip().lower()
        if tx_type not in ("income", "expense"):
            messagebox.showerror("Error", "Type must be 'income' or 'expense'.")
            return

        category = category_entry.get().strip()
        description = desc_entry.get().strip()

        next_id = max([t["id"] for t in transactions], default=0) + 1

        transaction = {
            "id": next_id,
            "date": date_str,
            "amount": amount,
            "type": tx_type,
            "category": category,
            "description": description
        }

        transactions.append(transaction)
        save_data(transactions)

        messagebox.showinfo("Success", "Transaction added.")

        # clear fields
        amount_entry.delete(0, tk.END)
        desc_entry.delete(0, tk.END)

    # --- button ---
    add_button = tk.Button(root, text="Add transaction", command=on_add_click)
    add_button.grid(row=5, column=0, columnspan=2, pady=10)

    root.mainloop()


def add_transaction(transactions):
    date_str = input("Date (YYYY-MM-DD, leave empty for today): ").strip()
    if not date_str:
        date_str = datetime.today().strftime("%Y-%m-%d")

    amount_str = input("Amount: ").strip()
    try:
        amount = float(amount_str)
    except ValueError:
        print("Invalid amount.")
        return

    tx_type = input("Type (income/expense): ").strip().lower()
    if tx_type not in ("income", "expense"):
        print("Invalid type.")
        return

    category = input("Category (e.g., Food, Rent, Salary): ").strip()
    description = input("Description: ").strip()

    next_id = max([t["id"] for t in transactions], default=0) + 1

    transaction = {
        "id": next_id,
        "date": date_str,
        "amount": amount,
        "type": tx_type,
        "category": category,
        "description": description
    }

    transactions.append(transaction)
    save_data(transactions)
    print("Transaction added.")

def view_transactions(transactions):
    if not transactions:
        print("No transactions yet.")
        return

    for t in transactions:
        print(f"[{t['id']}] {t['date']} | {t['type'].upper()} | ${t['amount']:.2f} | {t['category']} | {t['description']}")

def monthly_summary(transactions):
    year_str = input("Year (e.g., 2025): ").strip()
    month_str = input("Month (1-12): ").strip()

    try:
        year = int(year_str)
        month = int(month_str)
    except ValueError:
        print("Invalid year or month.")
        return

    total_income = 0.0
    total_expenses = 0.0

    for t in transactions:
        try:
            d = datetime.strptime(t["date"], "%Y-%m-%d")
        except ValueError:
            continue

        if d.year == year and d.month == month:
            if t["type"] == "income":
                total_income += t["amount"]
            elif t["type"] == "expense":
                total_expenses += t["amount"]

    net = total_income - total_expenses

    print(f"\nSummary for {year}-{month:02d}")
    print(f"Total income:  ${total_income:.2f}")
    print(f"Total expenses: ${total_expenses:.2f}")
    print(f"Net:           ${net:.2f}")

def category_summary(transactions):
    if not transactions:
        print("No transactions yet.")
        return

    totals = {}

    for t in transactions:
        cat = t["category"] or "Uncategorized"
        amount = t["amount"]
        if t["type"] == "expense":
            amount = -amount

        if cat not in totals:
            totals[cat] = 0.0
        totals[cat] += amount

    print("\nCategory summary (income positive, expenses negative):")
    for cat, total in totals.items():
        print(f"{cat}: {total:.2f}")

def main():
    transactions = load_data()

    while True:
        print("\n=== Personal Finance Tracker ===")
        print("1. Add transaction")
        print("2. View all transactions")
        print("3. Monthly summary")
        print("4. Category summary")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_transaction(transactions)
        elif choice == "2":
            view_transactions(transactions)
        elif choice == "3":
            monthly_summary(transactions)
        elif choice == "4":
            category_summary(transactions)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    run_gui()
