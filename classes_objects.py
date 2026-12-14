class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("Student Course:", self.course)


student1 = Student("Akshata", 20, "BSc Computer Science")
student2 = Student("Priya", 21, "BCom")

print("Student 1 Details")
student1.display_details()

print("\nStudent 2 Details")
student2.display_details()
