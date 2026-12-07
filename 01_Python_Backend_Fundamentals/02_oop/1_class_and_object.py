"""
Class: A class is a blueprint or template used to create objects. It defines the attriburtes and methods that its object can have.
Object: An object is an instance of a class. it represent an actual entity created using the class blueprint.

"""
#Creating a class 
class Student:
    name = "Milan"
    age= 22

    def study(self): 
        print("Student is studying.")

#Creating an object
student1 = Student()

#Accessing attribute 
print(student1.name)
print(student1.age)

#Calling method
student1.study()