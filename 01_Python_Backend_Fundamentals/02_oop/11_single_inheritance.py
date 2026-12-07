"""
One child class inherits from one parent class.
"""
# Parent class
class Animal:
    def eat(self):
        print("Animal is eating")


# Child class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")


# Object creation
dog = Dog()

dog.eat()
dog.bark()