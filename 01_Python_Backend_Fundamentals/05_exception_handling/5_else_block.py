# The else block executes only when no exception occurs in the try block

try: 
    number = 10 / 0 
except ZeroDivisionError: 
    print("Cannot divide by zero!")
else: 
    print("Result: ", number)
    print("Calculate Successfull!")