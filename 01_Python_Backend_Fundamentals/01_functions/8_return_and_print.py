"""
print: Display information on the screen
Return: Sends a value back to the place where the function was called
"""
def add(a, b): 
    return a + b

result = add(2,2)
print(result)

def add(a, b):
    print(a + b)

result = add(10, 20)

print(result) #none: Because print() only displays the result. It does not return it. A function without an explicit return statement returns None 