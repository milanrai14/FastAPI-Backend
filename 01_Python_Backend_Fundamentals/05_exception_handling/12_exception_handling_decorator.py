"""
We are describing a Function Decorator for Exception Handling in Python.

A decorator takes a function as an argument, executes it inside a try-except block, and handles exceptions without allowing the exception to crash the entire program.
"""
def handle_exception(func): 
    def wrapper(*args, **kwargs): 
        try: 
            return func(*args, **kwargs)
        except Exception as e: 
            print(f"Error occured: {e}")
    return wrapper

@handle_exception
def divide(a,b): 
    return a /b
print(divide(10, 2))
print(divide(10, 0))
print("Program continues running...")

"""
1. handle_exception takes another function as an argument.
2. wrapper() executes the original function.
3. try executes the function safely.
4. except catches any exception.
5. return wrapper returns the wrapped function.
"""

@handle_exception
def get_user():
    return {"name": "Milan"}

@handle_exception
def calculate():
    return 100 / 0

@handle_exception
def read_data():
    return int("hello")


get_user()
calculate()
read_data()

print("Application is still running!")