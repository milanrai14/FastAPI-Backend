"""
A lambda function is a small, anonymous (nameless) function in Python that is defined using the lambda keyword. It can accept multiple arguments but contains only one expression.
lambda arguments: expression
"""

square = lambda x: x*x
print(square(5))

#One argument
greet = lambda name: "Hello " + name

print(greet("Milan"))

#two arguments
add = lambda a, b: a + b

print(add(10, 20))

#Finding the largest number
maximum = lambda a, b: a if a > b else b

print(maximum(10, 20))