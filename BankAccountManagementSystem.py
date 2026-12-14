
from datetime import datetime


# Custom Exception
class InsufficientBalanceError(Exception):
    pass


# Parent Class
class BankAccount:

    def __init__(self, name, account_number, pin, balance=0):
        self.name = name
        self.account_number = account_number
        self.__pin = str(pin)
        self.__balance = float(balance)
        self.transactions = []

        self.add_transaction("Account Created")

    # Transaction History
    def add_transaction(self, message):
        date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{date} - {message}")

    # PIN Authentication
    def verify_pin(self, entered_pin):
        return self.__pin == str(entered_pin)

    # Deposit Money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        self.__balance += amount
        self.add_transaction(f"Deposited Rs. {amount:.2f}")

        print("Money deposited successfully!")

    # Withdraw Money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient balance!")

        self.__balance -= amount
        self.add_transaction(f"Withdrawn Rs. {amount:.2f}")

        print("Money withdrawn successfully!")

    # Check Balance
    def check_balance(self):
        return self.__balance

    # Display Account Details
    def display_details(self):
        print("\n----- Account Details -----")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Account Type:", self.account_type())
        print("Balance: Rs.", round(self.__balance, 2))

    # Polymorphism
    def account_type(self):
        return "General Account"

    # Transaction History
    def view_transactions(self):
        print("\n----- Transaction History -----")

        if not self.transactions:
            print("No transactions available.")
        else:
            for transaction in self.transactions:
                print(transaction)


# Child Class - Savings Account
class SavingsAccount(BankAccount):

    def account_type(self):
        return "Savings Account"

    def calculate_interest(self, rate=4):
        interest = self.check_balance() * rate / 100
        print("Annual Interest: Rs.", round(interest, 2))


# Child Class - Current Account
class CurrentAccount(BankAccount):

    def account_type(self):
        return "Current Account"


# Bank Management System
class BankManagementSystem:

    def __init__(self):
        self.accounts = {}
        self.next_account_number = 1001

    # Create Account
    def create_account(self):
        print("\n----- Create New Account -----")

        name = input("Enter your name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        pin = input("Create a 4-digit PIN: ")

        if len(pin) != 4 or not pin.isdigit():
            print("Please enter a valid 4-digit PIN.")
            return

        print("\n1. Savings Account")
        print("2. Current Account")

        choice = input("Choose account type: ")

        if choice not in ["1", "2"]:
            print("Invalid account type.")
            return

        if choice == "1":
            account = SavingsAccount(
                name, self.next_account_number, pin
            )
        else:
            account = CurrentAccount(
                name, self.next_account_number, pin
            )

        self.accounts[self.next_account_number] = account

        print("\nAccount created successfully!")
        print("Your Account Number:", self.next_account_number)

        self.next_account_number += 1

    # Find Account
    def get_account(self):
        try:
            number = int(input("Enter account number: "))

            account = self.accounts.get(number)

            if account is None:
                print("Account not found.")
                return None

            pin = input("Enter your PIN: ")

            if not account.verify_pin(pin):
                print("Incorrect PIN!")
                return None

            return account

        except ValueError:
            print("Please enter a valid account number.")
            return None

    # Account Operations
    def account_operations(self):
        account = self.get_account()

        if account is None:
            return

        while True:
            print("\n----- Account Menu -----")
            print("1. Deposit Money")
            print("2. Withdraw Money")
            print("3. Check Balance")
            print("4. View Transaction History")
            print("5. Account Details")
            print("6. Calculate Interest")
            print("7. Back to Main Menu")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)

                elif choice == "2":
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)

                elif choice == "3":
                    print(
                        "Available Balance: Rs.",
                        round(account.check_balance(), 2)
                    )

                elif choice == "4":
                    account.view_transactions()

                elif choice == "5":
                    account.display_details()

                elif choice == "6":
                    if isinstance(account, SavingsAccount):
                        account.calculate_interest()
                    else:
                        print("Interest is available for Savings Account only.")

                elif choice == "7":
                    break

                else:
                    print("Invalid choice!")

            except ValueError as error:
                print("Invalid input:", error)

            except InsufficientBalanceError as error:
                print(error)

    # Main Menu
    def run(self):

        while True:
            print("\n==============================")
            print(" BANK ACCOUNT MANAGEMENT SYSTEM")
            print("==============================")

            print("1. Create Account")
            print("2. Access Existing Account")
            print("3. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_account()

            elif choice == "2":
                self.account_operations()

            elif choice == "3":
                print("Thank you for using our Bank System!")
                break

            else:
                print("Invalid choice! Please try again.")


# Main Program
if __name__ == "__main__":

    bank = BankManagementSystem()
    bank.run()
