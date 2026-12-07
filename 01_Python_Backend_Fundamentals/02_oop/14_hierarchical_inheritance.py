#Multiple child classes inherit from a single parent class

# Parent class
class Animal:
    def eat(self):
        print("Animals can eat")


# First child class
class Dog(Animal):
    def bark(self):
        print("Dog barks")


# Second child class
class Cat(Animal):
    def meow(self):
        print("Cat meows")


# Object creation
dog = Dog()
cat = Cat()

dog.eat()
dog.bark()

cat.eat()
cat.meow()