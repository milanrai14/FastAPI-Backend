"""
self represents the current instance of a class.
It allows us to access the attributes and methods belonging to that particular object.
"""

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


emp1 = Employee("Milan", 50000)
emp2 = Employee("Ram", 40000)

emp1.display()
emp2.display()