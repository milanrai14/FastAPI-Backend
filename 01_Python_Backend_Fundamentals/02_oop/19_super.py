"""
super() allows a child class to call methods from its parent class according to Python's method resolution order (MRO)
"""
class Person:

    def __init__(self, name):
        self.name = name


class Student(Person):

    def __init__(self, name, course):
        super().__init__(name)
        self.course = course


student = Student("Milan", "Computing")

print(student.name)
print(student.course)