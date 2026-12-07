"""
A static method does not require self or cls. It is used for related utility operations that do not need instance or class state.
"""
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


print(Calculator.add(10, 20))