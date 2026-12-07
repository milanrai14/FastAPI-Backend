"""
Complete Pratical Project: Employee Management System
"""

class Employee:

    company = "ABC Technologies"

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary

    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Company:", Employee.company)

    def get_salary(self):
        return self.__salary

    def update_salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
        else:
            print("Invalid salary")

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    @staticmethod
    def calculate_bonus(salary):
        return salary * 0.10


# Creating objects
emp1 = Employee("Milan", 101, 50000)
emp2 = Employee("Ram", 102, 40000)

# Display employee information
emp1.display_details()

# Access salary
print("Salary:", emp1.get_salary())

# Update salary
emp1.update_salary(60000)

# Calculate bonus
print("Bonus:", Employee.calculate_bonus(60000))

# Change company
Employee.change_company("XYZ Technologies")

print("New Company:", emp1.company)
