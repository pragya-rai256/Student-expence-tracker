import json
from datetime import datetime

# Load saved expenses
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    expenses = []


# Save expenses permanently
def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# Main program
print("===================================")
print("       STUDENT EXPENSE TRACKER")
print("===================================")

while True:
    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. View Expenses by Category")
    print("4. Calculate Total Expenses")
    print("5. Monthly Summary")
    print("6. Exit")
    print("7. Delete Expense")

    choice = input("\nEnter your choice: ")

    # Add Expense
    if choice == "1":
        name = input("Enter expense name: ")

        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid amount.")
            continue

        category = input("Enter category: ")

        date = input("Enter date (DD-MM-YYYY): ")

        try:
            datetime.strptime(date, "%d-%m-%Y")
        except ValueError:
            print("Invalid date! Please use DD-MM-YYYY.")
            continue

        expense = {
            "name": name,
            "amount": amount,
            "category": category,
            "date": date
        }

        expenses.append(expense)
        save_expenses()

        print("Expense added and saved successfully!")

    # View All Expenses
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses added yet.")
        else:
            print("\nYOUR EXPENSES")

            for i, expense in enumerate(expenses, start=1):
                print("--------------------")
                print("Number:", i)
                print("Name:", expense["name"])
                print("Amount: Rs.", expense["amount"])
                print("Category:", expense["category"])
                print("Date:", expense["date"])

    # Search by Category
    elif choice == "3":
        search_category = input("Enter category to search: ")
        found = False

        for expense in expenses:
            if expense["category"].lower() == search_category.lower():
                print("Name:", expense["name"])
                print("Amount: Rs.", expense["amount"])
                print("Category:", expense["category"])
                print("Date:", expense["date"])
                print("--------------------")
                found = True

        if not found:
            print("No expenses found in this category.")

    # Calculate Total
    elif choice == "4":
        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("Total Expenses: Rs.", total)

    # Monthly Summary
    elif choice == "5":
        month = input("Enter month (MM-YYYY): ")

        try:
            datetime.strptime(month, "%m-%Y")
            monthly_total = 0

            for expense in expenses:
                if expense["date"][3:10] == month:
                    monthly_total += expense["amount"]

            print("Monthly Expenses: Rs.", monthly_total)

        except ValueError:
            print("Invalid month! Use MM-YYYY format.")

    # Exit
    elif choice == "6":
        print("Thank you for using Student Expense Tracker!")
        break

    # Delete Expense
    elif choice == "7":
        if len(expenses) == 0:
            print("No expenses available to delete.")
        else:
            for i, expense in enumerate(expenses, start=1):
                print(i, ".", expense["name"], "- Rs.", expense["amount"])

            try:
                number = int(input("Enter expense number to delete: "))

                if 1 <= number <= len(expenses):
                    deleted = expenses.pop(number - 1)
                    save_expenses()
                    print(deleted["name"], "deleted successfully!")
                else:
                    print("Invalid expense number.")

            except ValueError:
                print("Please enter a valid number.")

    else:
        print("Invalid choice. Try again.")