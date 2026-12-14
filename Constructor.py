class Employee:

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee ID:", self.emp_id)
        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)


emp1 = Employee(101, "Rahul", "IT", 25000)
emp2 = Employee(102, "Priya", "HR", 30000)

print("Employee 1 Details")
emp1.display_details()

print("\nEmployee 2 Details")
emp2.display_details()
