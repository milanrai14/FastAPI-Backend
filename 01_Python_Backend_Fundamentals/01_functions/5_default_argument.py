# A parameter has a default value if no argument is provided.

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Milan")


#Example 2
def student(name, age=20):
    print("Name:", name)
    print("Age:", age)


student("Milan")