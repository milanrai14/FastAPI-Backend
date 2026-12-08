# The finally block always executes, whether an ecveption occurs or not 

try: 
    number = 10 / 2
except ZeroDivisionError: 
    print("Cannot divide by zero")
finally: 
    print("Program execution completed.")