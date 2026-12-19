"""
Schemas define the structure of request and response data using Pydantic.

They are mainly used for data validation, serialization, and controlling what information an API accepts or returns.
"""
from pydantic import BaseModel, ConfigDict, EmailStr


class UserCreate(BaseModel):
    name: str
    email: EmailStr


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)