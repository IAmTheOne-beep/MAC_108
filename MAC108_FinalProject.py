#Objective: Build an application that tracks user income and expenses
#           Fetch live currency exchange rates or financial data via public API, parse JSON response
#           Store structured transaction records

#       1)  Create a class to store individual records, create a class that holds a list of transaction
#           objects and manages overall operations
#       2)  Store transactions dynamically, use immutable tuples for fixed categories, implement a set to
#           track unique transaction categories or unique dates where activity occurred, ensuring no
#           duplicate category listings
#       3)  Build a continuous loop that allows the user to log a new transaction, view all active
#           transactions, calculate and display current net Balance, fetch live currency conversion data
#           via API, exit the system safely using break (make sure to prevent error handling)
#       4)  Use requests library to connect to a free, public API such as:
#           [open.er-api.com/v6/latest/USD](https://open.er-api.com/v6/latest/USD)).
#           Parse the returned JSON using Python dictionaries to extract live exchange rates, allow the
#           user to convert total balance into foreign currency of their choice
#       5)  Clean, well commented code that follows PEP 8 guidelines and snake_case naming conventions
#           Proper use of Git version control: student must show a clean commit history with multiple
#           commits on their GitHub repository

import requests

#First we define the Transaction class to store indivdual records of transactions, assigning values to
#the attributes amount, category, type, and date.
class Transaction:
    def __init__(self, amount, category, type, date):
        self.amount = amount
        self.category = category
        self.type = type
        self.date = date

#We define the budgetManager class to hold all the transactions, it starts with an empty list of 
#transactions every time we call it. Then we define the add_transaction method to add a new 
#transaction to the list of transactions. We also define the get_balance method to calculate the
#current balance by iterating through the list of transactions and adding or subtracting the amounts
#based on the transaction type (salary or spending). We create two methods for the categories and
#the dates of the transactions, 
class BudgetManager:
    def __init__(self):
        self.transactions = []

#For every transaction we add, we append it to the transactions list.
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
#For every transaction in the transactions list, we check if the transaction type is income or
#expense, and we add or subtract the amount.
    def get_balance(self):
        balance = 0
        for item in self.transactions:
            if item.type == "income":
                balance += item.amount
            elif item.type == "expense":
                balance -= item.amount
        return balance
    def unique_categories(self):
        return {item.category for item in self.transactions}
    def unique_dates(self):
        return {item.date for item in self.transactions}
#We define the view transactions method to display all the inputted transactions
    def view_transactions(self):
        if not self.transactions:
            print("No transactions recorded.")
            return
        for item in self.transactions:
            print(
                f"{item.date} | {item.type} | "
                f"{item.category} | ${item.amount:.2f}")
        print("Unique Categories:", ", ".join(self.unique_categories()))
        print("Active Dates:", ", ".join(self.unique_dates()))

#Created simple immutable tuple of types of transactions
CATEGORIES = ("Food", "Rent", "Job", "Utilities", "Entertainment")
#We created a function to convert the current balance to any foreign currency using the API.
#User will input currency code, function will get the rate from the API, then calculate.
def convert_currency(balance_usd):
    currency = input("Target currency code (e.g., EUR, GBP, JPY): ").strip().upper()
    url = "https://open.er-api.com/v6/latest/USD"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
#We parse the JSON response to get the rates.
        data = response.json()
        rates = data["rates"]
        if currency not in rates:
            print("Unsupported currency code.")
            return
        converted = balance_usd * rates[currency]
        print(f"${balance_usd:.2f} USD = {converted:.2f} {currency}")
#If we try to reach the API and it fails, we have a message ready.
    except (requests.RequestException, KeyError, ValueError):
        print("Server might be down, check connection and server and try again.")

#This is our main function running the program
def main():
    manager = BudgetManager()

#Menu display in a while loop
    while True:
        print(
            "\nPersonal Finance and Budget Tracker\n"
            "1. Log a new transaction\n"
            "2. View all active transactions\n"
            "3. Display current net balance\n"
            "4. Convert balance to foreign currency\n"
            "5. Exit"
        )
        choice = input("Please select an option: ").strip()
#Choice 1 will log new transactions (inputting amount, type, category, date), we check validity
#then print a saved message
        if choice == "1":
            try:
                amount = float(input("Amount: "))
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            type = input("Type (income/expense): ").strip().lower()
            if type not in ("income", "expense"):
                print("Please use 'income' or 'expense'.")
                continue
            print("Categories:", ", ".join(CATEGORIES))
            category = input("Category: ").strip()
            if category not in CATEGORIES:
                print("Invalid category. Please choose from the listed categories.")
                continue
            date = input("Date (YYYY-MM-DD): ").strip()
            manager.add_transaction(
                Transaction(amount, category, type, date)
            )
            print("Saved.")
#Choice 2 will call the view_transactions method to show all inputted transactions
        elif choice == "2":
            manager.view_transactions()
#Choice 3 will display the baalance.
        elif choice == "3":
            print(f"Current balance: ${manager.get_balance():.2f}")
#Choice 4 will convert the balance using the convert function
        elif choice == "4":
            convert_currency(manager.get_balance())

        elif choice == "5":
            break

        else:
            print("Please choose a valid response (1-5).")

main()