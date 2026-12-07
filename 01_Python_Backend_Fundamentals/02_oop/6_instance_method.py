"""
An instance method works with individual object data and takes self as its first parameter.
"""
class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Student:", self.name)


student = Student("Milan")
student.display()