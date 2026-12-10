"""
A basic nested model is created when one Pydantic model is used as field
inside another pydantic model.
"""
from pydantic import BaseModel

class Address(BaseModel):
    city: str 
    country: str 
    street: str

class Student(BaseModel): 
    name: str
    age: int 
    address: Address

student = Student(
    name="Milan",
    age=22,
    address={
        "city": "Itahari",
        "country": "Nepal",
        "street": "Main Road"
    }
)

print(student)
print(student.address.city)
