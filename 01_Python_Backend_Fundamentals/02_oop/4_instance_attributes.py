"""
Instance attributes belong to individual objects. Each object can have different values.
"""
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Milan", 22)
student2 = Student("Ram", 21)

print(student1.name)
print(student2.name)