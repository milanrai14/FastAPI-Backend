"""
One child class inherits from two or more parent classes.
"""
# First parent class
class Father:
    def father_property(self):
        print("Father owns a house")


# Second parent class
class Mother:
    def mother_property(self):
        print("Mother owns a car")


# Child class
class Child(Father, Mother):
    def child_property(self):
        print("Child has personal savings")


child = Child()

child.father_property()
child.mother_property()
child.child_property()