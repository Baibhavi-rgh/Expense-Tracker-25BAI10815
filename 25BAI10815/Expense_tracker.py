import json
import os
import csv
from datetime import datetime

EXP_FILE = "expenses.json"
BACKUP_FILE = "expenses_backup.json"
PASS_FILE = "password.txt"
# Helper Functions
def load_expenses():
    if not os.path.exists(EXP_FILE):
        return []
    with open(EXP_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    """Save and create automatic backup."""
    with open(EXP_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

    # Backup
    with open(BACKUP_FILE, "w") as b:
        json.dump(expenses, b, indent=4)


def set_password():
    pwd = input("Set a new password: ")
    with open(PASS_FILE, "w") as f:
        f.write(pwd)
    print("Password saved successfully!\n")


def check_password():
    if not os.path.exists(PASS_FILE):
        print("No password found. Create one:")
        set_password()

    stored = open(PASS_FILE, "r").read().strip()

    for _ in range(3):
        user = input("Enter password to unlock: ")
        if user == stored:
            print("Access granted!\n")
            return True
        print("Wrong password!")
    
    print("Too many attempts. Exiting...")
    exit()
# Main feature functions
def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    category = input("Enter category (Food, Travel, Bills, etc.): ")
    date = input("Enter date (YYYY-MM-DD): ")
    desc = input("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "date": date,
        "description": desc
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n----- All Expenses -----")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['date']} | ₹{exp['amount']} | {exp['category']} | {exp['description']}")
    print()


def edit_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    try:
        index = int(input("Choose expense number to edit: ")) - 1
        if index < 0 or index >= len(expenses):
            print("Invalid choice!\n")
            return
    except ValueError:
        print("Invalid input!")
        return

    print("Leave field empty to keep original.")

    new_amount = input("New amount: ")
    new_category = input("New category: ")
    new_date = input("New date (YYYY-MM-DD): ")
    new_desc = input("New description: ")

    if new_amount:
        expenses[index]["amount"] = float(new_amount)
    if new_category:
        expenses[index]["category"] = new_category
    if new_date:
        expenses[index]["date"] = new_date
    if new_desc:
        expenses[index]["description"] = new_desc

    save_expenses(expenses)
    print("Edited successfully!\n")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return

    try:
        index = int(input("Choose expense number to delete: ")) - 1
        if index < 0 or index >= len(expenses):
            print("Invalid choice!")
            return
    except ValueError:
        print("Invalid input!")
        return

    expenses.pop(index)
    save_expenses(expenses)
    print("Deleted successfully!\n")


def category_summary(expenses):
    summary = {}
    for exp in expenses:
        summary[exp["category"]] = summary.get(exp["category"], 0) + exp["amount"]

    print("\n--- Category Summary ---")
    for cat, total in summary.items():
        print(f"{cat}: ₹{total}")
    print()


def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ")

    total = sum(exp["amount"] for exp in expenses if exp["date"].startswith(month))

    print(f"\nTotal expenses for {month}: ₹{total}\n")


def search_expenses(expenses):
    print("\nSearch by:")
    print("1. Category")
    print("2. Date")
    print("3. Amount Range")

    choice = input("Choose: ")

    if choice == "1":
        cat = input("Enter category: ")
        results = [e for e in expenses if e["category"].lower() == cat.lower()]

    elif choice == "2":
        date = input("Enter date (YYYY-MM-DD): ")
        results = [e for e in expenses if e["date"] == date]

    elif choice == "3":
        try:
            low = float(input("Low amount: "))
            high = float(input("High amount: "))
        except ValueError:
            print("Invalid range!")
            return
        results = [e for e in expenses if low <= e["amount"] <= high]

    else:
        print("Invalid choice!")
        return

    print("\n--- Search Results ---")
    if results:
        for r in results:
            print(f"{r['date']} | ₹{r['amount']} | {r['category']} | {r['description']}")
    else:
        print("No matching expenses found.")
    print()


def export_csv(expenses):
    with open("expenses_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Amount", "Category", "Date", "Description"])
        for exp in expenses:
            writer.writerow([exp["amount"], exp["category"], exp["date"], exp["description"]])

    print("Exported to expenses_export.csv\n")


def ascii_chart(expenses):
    print("\n--- Expense Chart (Category-wise) ---")
    summary = {}
    for e in expenses:
        summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]

    for cat, amount in summary.items():
        bars = "#" * int(amount // 100)  # each # represents ₹100
        print(f"{cat:<10}: {bars} ({amount})")
    print()


def sort_expenses(expenses):
    print("\nSort by:")
    print("1. Amount")
    print("2. Date")

    choice = input("Choose: ")

    if choice == "1":
        expenses.sort(key=lambda x: x["amount"])
    elif choice == "2":
        expenses.sort(key=lambda x: x["date"])
    else:
        print("Invalid choice!")
        return

    save_expenses(expenses)
    print("Sorted successfully!\n")
# Main Loop
def main():
    check_password()  # simple lock
    expenses = load_expenses()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Edit Expense")
        print("4. Delete Expense")
        print("5. Category Summary")
        print("6. Monthly Summary")
        print("7. Search Expense")
        print("8. Export as CSV")
        print("9. ASCII Chart")
        print("10. Sort Expenses")
        print("11. Set/Change Password")
        print("12. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            edit_expense(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            category_summary(expenses)
        elif choice == "6":
            monthly_summary(expenses)
        elif choice == "7":
            search_expenses(expenses)
        elif choice == "8":
            export_csv(expenses)
        elif choice == "9":
            ascii_chart(expenses)
        elif choice == "10":
            sort_expenses(expenses)
        elif choice == "11":
            set_password()
        elif choice == "12":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main()