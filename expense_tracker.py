import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it doesn't exist
def create_file():
    try:
        with open(FILE, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses from CSV
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Add a new expense
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()

        amount = float(input("Enter amount: "))

        if not category or not description:
            print("Category and description cannot be empty!")
            return

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        with open(FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writerow(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount! Please try again.")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\nDATE         CATEGORY       DESCRIPTION       AMOUNT")
    print("-" * 60)

    for e in expenses:
        print(
            f"{e['date']:<13}"
            f"{e['category']:<15}"
            f"{e['description']:<18}"
            f"Rs. {float(e['amount']):.2f}"
        )


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice: ")

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        filtered = [
            e for e in expenses
            if e["date"].startswith(month)
        ]

    else:
        print("Invalid choice!")
        return

    if filtered:
        for e in filtered:
            print(e)
    else:
        print("No matching expenses found.")


# Show category summaries
def summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    totals = defaultdict(float)

    for e in expenses:
        totals[e["category"]] += float(e["amount"])

    print("\nEXPENSE SUMMARY")
    print("-" * 30)

    for category, amount in totals.items():
        print(f"{category}: Rs. {amount:.2f}")

    grand_total = sum(totals.values())

    biggest = max(expenses, key=lambda e: float(e["amount"]))

    print("-" * 30)
    print(f"Grand Total: Rs. {grand_total:.2f}")

    print(
        f"Biggest Expense: {biggest['description']} "
        f"(Rs. {float(biggest['amount']):.2f})"
    )


# Main menu
def main():

    create_file()

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()