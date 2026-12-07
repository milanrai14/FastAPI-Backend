#Variable-Length Arguments (*args) are used when we dont know how many positional arguments will be passed.

def add(*numbers): 
    print(sum(numbers))

add(10, 20, 30)
add(10, 20, 30, 40, 50)

#Example 2
def student(name, *subjects):
    print("Student Name:", name)
    print("Subjects:", subjects)


student("Milan", "Python", "SQL", "FastAPI", "Django")