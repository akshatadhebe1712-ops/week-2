# OOP Based Calculator

class Calculator:

    def __init__(self):
        self.result = 0

    def add(self, a, b):
        self.result = a + b
        return self.result

    def subtract(self, a, b):
        self.result = a - b
        return self.result

    def multiply(self, a, b):
        self.result = a * b
        return self.result

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        self.result = a / b
        return self.result

    def power(self, a, b):
        self.result = a ** b
        return self.result

    def percentage(self, a, b):
        self.result = (a * b) / 100
        return self.result


# Main Program

calculator = Calculator()

while True:

    print("\n===== OOP CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Percentage")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 7:
            print("Thank you for using Calculator!")
            break

        if choice < 1 or choice > 7:
            print("Invalid choice!")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == 1:
            result = calculator.add(num1, num2)

        elif choice == 2:
            result = calculator.subtract(num1, num2)

        elif choice == 3:
            result = calculator.multiply(num1, num2)

        elif choice == 4:
            result = calculator.divide(num1, num2)

        elif choice == 5:
            result = calculator.power(num1, num2)

        elif choice == 6:
            result = calculator.percentage(num1, num2)

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers!")

    except ZeroDivisionError as error:
        print(error)
