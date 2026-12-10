"""
A basic Pydantic model defines a simple data structure using Python type hints.
It ensures that the provided data follows the declared filed types.
"""
from pydantic import BaseModel

class Student(BaseModel): 
    name: str
    age: int
    email: str

student = Student(name="Milan", age=20, email="milan@gmail.com")
print(student)
print(student.name)
print(student.age)

"""
- BaseModel: Base class provided by Pydantic.
- Student: Defines a student data model.
- name: str: Name must be a string.
- age: int: Age must be an integer.
- email: str: Email is represented as a string.
- Student(): Creates and validates a student object.
"""