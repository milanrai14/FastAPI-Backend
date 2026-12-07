"""
Inheritance is an OOP concept in which one class acquires attributes and methods from another class.

The existing class is called the Parent Class, and the new class is called the Child Class.
"""
class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.bark()