#We can user multiple except blocks to handle different types of exception.

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

except TypeError:
    print("Invalid data types.")

except Exception as e:
    print("Unexpected error:", e)

# Always place specific exceptions before the general Exception class.
