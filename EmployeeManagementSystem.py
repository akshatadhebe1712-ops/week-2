# Employee Management System
# Concepts: Class, Object, Constructor, Encapsulation,
# Methods, Dictionary, Exception Handling

class Employee:

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)


class EmployeeManagement:

    def __init__(self):
        self.employees = {}

    def add_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))

            if emp_id in self.employees:
                print("Employee ID already exists!")
                return

            name = input("Enter Employee Name: ")
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))

            if salary < 0:
                print("Salary cannot be negative!")
                return

            employee = Employee(emp_id, name, department, salary)
            self.employees[emp_id] = employee

            print("Employee added successfully!")

        except ValueError:
            print("Please enter valid numeric values!")

    def view_employees(self):
        if not self.employees:
            print("No employee records found!")
            return

        print("\n----- Employee List -----")

        for employee in self.employees.values():
            employee.display_details()

    def search_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to search: "))

            if emp_id in self.employees:
                print("\nEmployee Found:")
                self.employees[emp_id].display_details()
            else:
                print("Employee not found!")

        except ValueError:
            print("Please enter a valid Employee ID!")

    def update_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to update: "))

            if emp_id not in self.employees:
                print("Employee not found!")
                return

            employee = self.employees[emp_id]

            employee.name = input("Enter New Name: ")
            employee.department = input("Enter New Department: ")
            new_salary = float(input("Enter New Salary: "))

            if new_salary < 0:
                print("Salary cannot be negative!")
                return

            employee.salary = new_salary

            print("Employee updated successfully!")

        except ValueError:
            print("Please enter valid values!")

    def delete_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to delete: "))

            if emp_id in self.employees:
                del self.employees[emp_id]
                print("Employee deleted successfully!")
            else:
                print("Employee not found!")

        except ValueError:
            print("Please enter a valid Employee ID!")


# Main Program

management = EmployeeManagement()

while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            management.add_employee()

        elif choice == 2:
            management.view_employees()

        elif choice == 3:
            management.search_employee()

        elif choice == 4:
            management.update_employee()

        elif choice == 5:
            management.delete_employee()

        elif choice == 6:
            print("Thank you for using Employee Management System!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")

    except ValueError:
        print("Please enter a valid menu number!")
