class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance or invalid amount!")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.__balance)


account1 = BankAccount("Rahul", 5000)

account1.display_balance()

account1.deposit(2000)
account1.withdraw(1000)

print("\nAfter Transactions:")
account1.display_balance()
