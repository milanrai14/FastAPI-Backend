"""
Pydantic models are Python classes used to define the structure and data types of request
bodies. They allow FastAPI to automatically validate incoming JSON data and convert valid 
data into python objects.

Pydantic models are commonly used in backend development because they make request
handling more organized, reuseable, and maintainable.
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Define Pydantic Model
class User(BaseModel): 
    username: str 
    email: str
    age: int
    is_active: bool = True

#Create User Endpoint
@app.post("/users")
async def create_user(user: User):
    return{
        "message": "User created successfully", 
        "user": user
    }