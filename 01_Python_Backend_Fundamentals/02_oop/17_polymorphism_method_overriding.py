"""
Method overriding occurs when a child class provides its own implementation of a method inherited from its parent class.

"""
class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


# Creating objects
dog = Dog()
cat = Cat()

dog.sound()
cat.sound()