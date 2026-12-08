#: Reads JSON data using json.load() and accesses individual values.
import json

with open("files/student.json", "r") as file:

    student = json.load(file)

print("Student Details:")

print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])
print("College:", student["college"])