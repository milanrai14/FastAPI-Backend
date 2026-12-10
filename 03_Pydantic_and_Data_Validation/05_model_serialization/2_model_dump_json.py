"""
The model_dump_json() method converts a Pydantic model instance into a JSON-formatted string.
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

student_json = student.model_dump_json(indent=4)

print(student_json)
print(type(student_json))
