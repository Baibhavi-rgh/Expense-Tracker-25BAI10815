Problem Statement
Managing personal expenses manually is often time-consuming and error-prone.
Many people struggle to track daily spending, categorize expenses, generate monthly reports, 
or summarize spending patterns.
This project aims to create a simple, beginner-friendly, and interactive CLI tool that allows users to record, organize, analyze, and visualize their expenses while maintaining persistence across sessions.

Objectives
Allow users to add, view, edit, and delete expenses.
Provide category-wise and monthly summaries.
Enable searching and sorting of expenses for better tracking.
Export expense data to CSV format for external usage.
Provide ASCII-based visual charts for category-wise spending.
Implement a simple password lock for basic security.
Maintain automatic backups to prevent data loss.

Target Users
Students or professionals who want to manage their personal finances.
Beginners learning Python programming and file handling.
Anyone who prefers a lightweight CLI tool over heavy accounting software.

Scope of the Project
Track all personal expenses with essential details: amount, category, date, and description.
Provide basic reports and analytics for informed spending decisions.
Export and maintain data for future reference.
Extendable to more advanced features like multiple users or graphical reports.

Functional Requirements
Add, view, edit, and delete expense records.
Category-wise summary of expenses.
Monthly summary based on user-specified month.
Search expenses by category, date, or amount range.
Sort expenses by date or amount.
Export expenses to a CSV file.
Display ASCII bar charts for category-wise visualization.
Password protection for program access.
Automatic backup of the expense file.

Non-Functional Requirements
Usability: CLI interface should be simple and intuitive.
Reliability: Proper error handling for invalid inputs or missing files.
Maintainability: Modular code with clear functions for future extensions.
Performance: Efficient file I/O operations even with large expense data.
Security: Basic password protection to prevent unauthorized access.

Tools & Technologies
Programming Language: Python 3
File Handling: JSON (for persistent storage), CSV (for export)
Libraries: os, csv, datetime
Development Environment: Any Python IDE or text editor