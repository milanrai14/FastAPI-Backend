# A child class inherits from another child class, forming multiple level of inheritance.
# Grandparent class
class Grandfather:
    def grandfather_method(self):
        print("Grandfather's property")


# Parent class
class Father(Grandfather):
    def father_method(self):
        print("Father's property")


# Child class
class Son(Father):
    def son_method(self):
        print("Son's property")


son = Son()

son.grandfather_method()
son.father_method()
son.son_method()