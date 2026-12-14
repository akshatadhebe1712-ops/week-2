class Employee:

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)

    def update_salary(self, new_salary):
        self.salary = new_salary
        print("Salary updated successfully!")


emp1 = Employee("Rahul", "IT", 25000)

print("Before Salary Update:")
emp1.display_details()

emp1.update_salary(30000)

print("\nAfter Salary Update:")
emp1.display_details()
