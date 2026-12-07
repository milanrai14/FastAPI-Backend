# A combination of two or more types of inheritance.
# Parent class
class Person:
    def show_person(self):
        print("I am a person")


# Hierarchical inheritance
class Student(Person):
    def study(self):
        print("I am studying")


class Employee(Person):
    def work(self):
        print("I am working")


# Multiple inheritance
class TeachingAssistant(Student, Employee):
    def assist(self):
        print("I assist in teaching")


# Object creation
ta = TeachingAssistant()

ta.show_person()
ta.study()
ta.work()
ta.assist()