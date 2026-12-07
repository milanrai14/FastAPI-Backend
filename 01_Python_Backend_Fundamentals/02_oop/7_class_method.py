"""
A class method works with the class level data. It uses the @classmethod decorator and takes cls as its first parameter
"""
class Student:

    college = "IIC"

    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college


Student.change_college("IIC Nepal")

print(Student.college)