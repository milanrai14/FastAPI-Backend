#Stores python dictonary data in a JSON file using json.dump()

import json

student = {
    "name": "Milan",
    "age": 22,
    "course": "Computing",
    "college": "IIC"
}

with open("files/student.json", "w") as file:

    json.dump(student, file, indent=4)

print("JSON data written successfully!")