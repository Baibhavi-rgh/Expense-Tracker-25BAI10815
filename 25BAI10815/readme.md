Expand Tracker CLI
A command-line based Expense Tracker written in Python.
Keep track of your expenses, view reports, search, sort, and export all your data from your terminal!
Features:
 Core Features-
   Add Expense: Enter amount, category, date, and description.
   View Expenses: List all recorded expenses with details.
   Edit Expense: Modify existing expense records.
   Delete Expense: Remove any expense from your records.
   Analytics & Reports
   Category Summary: See total spending by category.
   Monthly Summary: Calculate total expenses for a specific month.
   ASCII Chart: Visual representation of category-wise spending.
 Utility Features-
  Search Expenses: Filter by category, date, or amount range.
  Sort Expenses: Sort by date or amount.
  Export to CSV: Save all expenses in a CSV file for external use.
  Automatic Backup: Maintains a backup JSON file.
  Security:
   Password Lock: Simple password protection for the program.
   Set/Change Password: Update the password anytime.

Technologies Used:
 Python 3
 JSON for data storage
 CSV module for exporting data
 Datetime module for handling dates
 OS module for file management

Installation & Setup
 Clone the repository
  git clone <your-repo-url>
 Install Python 3 (if not installed)
 Run the program
  python expense_tracker.py
 Set a password (first-time run only)

How to Use
 Add Expense: Enter amount, category, date (YYYY-MM-DD), and a description.
 View All Expenses: Displays all saved expenses.
 Edit/Delete Expense: Choose the expense number to modify/remove.
 Category Summary: Shows total spent per category.
 Monthly Summary: Displays total for a selected month.
 Search Expenses: Filter expenses by category, date, or amount range.
 Export CSV: Saves expenses as expenses_export.csv.
 ASCII Chart: Shows a text-based bar chart for category-wise spending.
 Sort Expenses: Sort by amount or date.
 Set/Change Password: Protect your data with a password.

File Structure:
expense-tracker/
│
├── expense_tracker.py   # Main program file
├── expenses.json        # JSON file storing expense data
├── expenses_backup.json # Automatic backup file
├── password.txt         # Stores password
└── README.md

Sample Output
===== Expense Tracker =====
1. Add Expense
2. View All Expenses
3. Edit Expense
4. Delete Expense
5. Category Summary
6. Monthly Summary
7. Search Expense
8. Export as CSV
9. ASCII Chart
10. Sort Expenses
11. Set/Change Password
12. Exit
Choose option: 1
Enter amount: 250
Enter category (Food, Travel, Bills, etc.): Food
Enter date (YYYY-MM-DD): 2025-11-25
Enter description: Lunch at cafe
Expense added successfully!