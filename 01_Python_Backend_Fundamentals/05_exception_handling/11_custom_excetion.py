"""
A custom exception is user-defined exception created by a developer
to handle specific application errors.

Python allows us to create custom exception using classes that inherit
from the build-in Exception class
"""
"""
Syntax: 
class CustomError(Exception): 
    pass
"""
#Age validation
class InvalidAgeError(Exception): 
    pass 

def check_age(age): 
    if age < 18: 
        raise InvalidAgeError("Age must be 18 0r above")
    return "Access granted"

try: 
    result = check_age(15)
    print(result)
except InvalidAgeError as e: 
    print("Error: ", e)