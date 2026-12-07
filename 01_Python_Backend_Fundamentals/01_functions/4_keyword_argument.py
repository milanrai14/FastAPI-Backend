# Values are passed using parameter name

def student(name, age): 
    print(name, age)


student(age=20, name="Milan")


#Example 2
def student(name, age, address):
    print("Name:", name)
    print("Age:", age)
    print("Address:", address)


student(name="Milan", age=22, address="Nepal")