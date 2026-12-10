"""
Required fields are fields that must be provided when creating a model, 
whereas optional field can accept None or may have default value.
"""
from pydantic import BaseModel

class Student(BaseModel): 
    name: str 
    age: int
    email : str | None = None
    phone: str | None = None

student = Student(
    name="Milan",
    age=21
)

print(student)
