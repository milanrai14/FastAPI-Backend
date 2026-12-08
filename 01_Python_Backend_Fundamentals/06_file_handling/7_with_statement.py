"""
The with state automatically closes the file after completing the operation
"""
with open("files/students.txt", "r") as file:

    content = file.read()

    print(content)

print("File automatically closed!")