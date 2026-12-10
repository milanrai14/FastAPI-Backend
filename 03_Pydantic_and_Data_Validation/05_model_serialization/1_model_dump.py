"""
The model_dump() method converts a Pydantic model instance into a Python
dictionary.
"""

from pydantic import BaseModel

class Student(BaseModel): 
    name: str 
    age: int 
    email: str

student = Student(
    name="Milan",
    age=22,
    email="milan@example.com"
)
print("Type: ", type(student))

student_data = student.model_dump()

print(student_data)
print(type(student_data))
