# Keyword variable length arguments(**kwargs): used when we dont know how many keyboard arguments will be passed.

def student(**details): 
    print(details)

student(name="Milan", age=20, course="Computing")