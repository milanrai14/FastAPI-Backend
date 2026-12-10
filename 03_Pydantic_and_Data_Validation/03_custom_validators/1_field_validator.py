"""
A field validator is used to validate or modify the value of an individual field
before or after standard Pydantic validation.
"""

from pydantic import BaseModel, field_validator

class User(BaseModel): 
    username: str 
    email: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, value): 
        if len(value) < 3:
            raise ValueError("Username must contain at least 3 characters")
        return value.lower()

user = User(
        username="Milan", 
        email= "milan@gmail.com"
    )
print(user)

"""
- @field_validator("username"): Applies validation to the username field.
- @classmethod: Defines the validator as a class method.
- value: Contains the field value.
- raise ValueError: Raises an error when validation fails.
- return value.lower(): Converts the username into lowercase.
"""