# The except block handles exceptions generated inside the try block

try: 
    number = 10 / 0
except ZeroDivisionError: 
    print("Cannot divide by zero!")