"""
A model validato is used to validate multiple fields together. It is useful when
the validity of one field depends on other field.

For example, checking whether a user's password and comfirm password match.
"""

from pydantic import BaseModel, model_validator

class User(BaseModel): 
    username: str 
    password: str 
    confirm_password: str

    @model_validator(mode="after")
    def validate_password(self): 
        if self.password != self.confirm_password:
            raise ValueError(
                "Password do not match"
            )
        return self
user = User(
    username="milan",
    password="12345678",
    confirm_password="12345678"
)

print(user)

"""
- @model_validator: Defines a validator for the complete model.
- mode="after": Runs validation after the model fields have been validated.
- self.password: Accesses the password field.
- self.confirm_password: Accesses the confirmation field.
- return self: Returns the validated model.
"""