"""
Class attributes are shared by all instances unless an instance overrides the attribute.
"""
class Student:

    college = "Itahari International College"

    def __init__(self, name):
        self.name = name


student1 = Student("Milan")
student2 = Student("Ram")

print(student1.college)
print(student2.college)