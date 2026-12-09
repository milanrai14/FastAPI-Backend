"""
Request body validation is the process of checking incoming data to ensure that it follows
the expected structure, data types, and constraints before processing it.

FastAPI uses Pydantic to validate request body data automatically. We can also define
additional validation rules using Field()

For example, you can specify minimum and maximum lengths for usernames, minimum prices for products, and numerical ranges for age.

"""

from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

class User(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=20
    )

    email: EmailStr

    age: int = Field(
        ge=18,
        le=100
    )

    password: str = Field(
        min_length=8
    )


@app.post("/register")
async def register_user(user: User):

    return {
        "message": "User registered successfully",
        "user": {
            "username": user.username,
            "email": user.email,
            "age": user.age
        }
    }