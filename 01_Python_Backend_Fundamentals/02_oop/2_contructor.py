"""
A constructor is a special method used to initilize an object's attribute when an object is created.

Python commonly uses the __init__() method for this purpise.
"""
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Milan", 22)
student2 = Student("Ram", 21)

student1.display()
student2.display()