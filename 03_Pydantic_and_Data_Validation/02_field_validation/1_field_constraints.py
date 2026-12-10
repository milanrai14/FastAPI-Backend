"""
Field constraints are rules applied to individual fields to restrict the values that
can be accepted, such as minimun length, maximum length, minimum value, and maximun value/
"""

from pydantic import BaseModel, Field

class User(BaseModel): 
    username: str = Field(
        min_length=3,
        max_length=20
    )
    age: int = Field(
        ge=18,
        le=60
    )
    salary: float = Field(
        ge=0
    )

user = User(
    username="milan", 
    age=22,
    salary=25000
)

print(user)