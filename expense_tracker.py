
import csv
from pathlib import Path
from datetime import datetime
import pandas as pd
import numpy as np


# CSV file location
folder = Path(__file__).resolve().parent
file_name = folder / "expenses.csv"


# Expense class
class Expense:

    def __init__(self, title, amount, category, date):
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

    # Convert expense data into dictionary
    def get_data(self):
        return {
            "Title": self.title,
            "Amount": self.amount,
            "Category": self.category,
            "Date": self.date
        }


# Load expenses from CSV file
def load_expenses():

    expenses = []

    if file_name.exists():
        try:
            with open(file_name, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    expenses.append(row)

        except (OSError, csv.Error) as error:
            print("Error loading file:", error)

    return expenses


# Save expenses into CSV file
def save_expenses(expenses):

    try:
        with open(file_name, "w", newline="") as file:

            columns = ["Title", "Amount", "Category", "Date"]

            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(expenses)

        print("\nExpense saved successfully!")

    except (OSError, csv.Error) as error:
        print("Error saving file:", error)


# Add a new expense
def add_expense(expenses):

    print("\n--- Add New Expense ---")

    title = input("Enter expense title: ").strip()
    category = input("Enter category: ").strip()

    if not title or not category:
        print("Title and category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        date = input("Enter date (YYYY-MM-DD): ")

        datetime.strptime(date, "%Y-%m-%d")

        new_expense = Expense(title, amount, category, date)

        expenses.append(new_expense.get_data())

        save_expenses(expenses)

    except ValueError:
        print("Please enter a valid amount and date.")


# Display all expenses
def view_expenses(expenses):

    print("\n--- All Expenses ---")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    data = pd.DataFrame(expenses)
    print(data.to_string(index=False))


# Calculate expense summary
def show_summary(expenses):

    print("\n--- Expense Summary ---")

    if len(expenses) == 0:
        print("No expenses available.")
        return

    data = pd.DataFrame(expenses)

    data["Amount"] = pd.to_numeric(data["Amount"])

    amounts = data["Amount"].to_numpy()

    print("Total Expenses:", np.sum(amounts))
    print("Average Expense:", np.mean(amounts))
    print("Highest Expense:", np.max(amounts))
    print("Lowest Expense:", np.min(amounts))

    # Calculate total for each category
    print("\nCategory Wise Expenses:")

    summary = data.groupby("Category")["Amount"].sum()

    print(summary)


# Search expenses by category
def filter_expenses(expenses):

    print("\n--- Search Expenses ---")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    category = input("Enter category to search: ").strip()

    data = pd.DataFrame(expenses)

    result = data[
        data["Category"].str.lower() == category.lower()
    ]

    if result.empty:
        print("No expenses found in this category.")
    else:
        print(result.to_string(index=False))


# Main program
def main():

    expenses = load_expenses()

    while True:

        print("     PERSONAL EXPENSE TRACKER")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Expense Summary")
        print("4. Search by Category")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_summary(expenses)

        elif choice == "4":
            filter_expenses(expenses)

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
