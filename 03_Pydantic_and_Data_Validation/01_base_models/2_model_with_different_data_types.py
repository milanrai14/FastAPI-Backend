"""
Pydantic models support different Python data types, including strings, 
integers, float, booleans, lists, and dictionaries.
"""

from pydantic import BaseModel

class Product(BaseModel): 
    name: str 
    price: float
    quantity: int 
    available: bool
    tags: list[str]
    specifications: dict[str, str]

product = Product(
    name="Laptop", 
    price="98765678976", 
    quantity=10,
    available=True,
    tags=["Electronics", "Computer"],
    specifications={
        "brand": "Dell",
        "color": "Black"
    }

)

print(product)