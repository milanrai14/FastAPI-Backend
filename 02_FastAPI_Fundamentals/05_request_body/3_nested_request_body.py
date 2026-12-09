"""
A nested request body is a request structure in which one pydantic model contains
another pydantic model or a collection of models.

It is useful when working with complex data structure such as user profiles, product
information, orders, address, and order details in a single request.
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Address Model
class Address(BaseModel): 
    city: str
    country: str 
    street: str

#Product model
class Product(BaseModel): 
    name: str 
    price: float
    quantity: int

#User Model
class User(BaseModel): 
    username: str 
    email: str
    address: Address
    product: list[Product]

@app.post("/users")
async def create_user(user: User):

    return {
        "message": "User and order details received successfully",
        "user": user
    }