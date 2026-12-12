# Week 5 - Project 2
# AskGov employee class

class Employee:

    def __init__(self, employee_id, name, department, role):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.role = role

    def display_profile(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")
        print(f"Role: {self.role}")


# Create employee objects
employee1 = Employee("EMP001", "Jordan", "IT", "employee")

employee2 = Employee("EMP002", "Taylor", "HR", "hr_admin")

employee3 = Employee("EMP003", "Morgan", "Finance", "supervisor")


# Display employee profiles
print("=== AskGov Employee Profiles ===")

employee1.display_profile()

print()

employee2.display_profile()

print()

employee3.display_profile()
