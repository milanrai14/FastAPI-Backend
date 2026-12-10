"""
Model validation is the process of creating a Pydantic model instance from external data and checking whether that data follows the model's declared structure and validation rules.

Pydantic provides model_validate() to validate Python dictionaries and other supported Python objects, and model_validate_json() to validate JSON data.
"""

from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str
    age: int = Field(ge=18)
    email: str

student_data = {
    "name": "Milan",
    "age": 22,
    "email": "milan@example.com"
}

student = Student.model_validate(student_data)

print(student)
