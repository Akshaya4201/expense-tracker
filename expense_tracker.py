
import csv
import os
from collections import defaultdict
from datetime import datetime

FILE_NAME = "expenses.csv"

def load_expenses():
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)
    return expenses

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive.")
            return
        note = input("Enter note: ")

        file_exists = os.path.exists(FILE_NAME)
        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            if not file_exists or os.path.getsize(FILE_NAME) == 0:
                writer.writerow(["date", "category", "amount", "note"])
            writer.writerow([date, category, amount, note])

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount.")

def show_totals(expenses):
    category_totals = defaultdict(float)
    month_totals = defaultdict(float)

    for expense in expenses:
        try:
            amount = float(expense["amount"])
            category_totals[expense["category"]] += amount
            month = expense["date"][:7]
            month_totals[month] += amount
        except (ValueError, KeyError, TypeError):
            continue

    print("\n--- Total by Category ---")
    for category, total in category_totals.items():
        print(f"{category}: {total:.2f}")

    print("\n--- Total by Month ---")
    for month, total in month_totals.items():
        print(f"{month}: {total:.2f}")

def import_messy_file():
    filename = input("Enter messy CSV filename: ")
    skipped = 0
    reasons = defaultdict(int)

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    datetime.strptime(row["date"], "%Y-%m-%d")
                    amount = float(row["amount"])

                    if amount <= 0 or not row["category"].strip():
                        raise ValueError("Invalid amount or category")

                    with open(FILE_NAME, "a", newline="") as output:
                        writer = csv.writer(output)
                        if os.path.getsize(FILE_NAME) == 0:
                            writer.writerow(["date", "category", "amount", "note"])
                        writer.writerow([
                            row["date"], row["category"],
                            amount, row.get("note", "")
                        ])

                except (ValueError, KeyError, TypeError):
                    skipped += 1
                    reasons["Invalid date, amount or category"] += 1

        print(f"Import completed. Skipped {skipped} bad rows.")
        for reason, count in reasons.items():
            print(f"{reason}: {count}")

    except FileNotFoundError:
        print("File not found.")

def main():
    expenses = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Totals")
        print("4. Import Messy CSV")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            expenses = load_expenses()
            for expense in expenses:
                print(expense)
        elif choice == "3":
            expenses = load_expenses()
            show_totals(expenses)
        elif choice == "4":
            import_messy_file()
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
