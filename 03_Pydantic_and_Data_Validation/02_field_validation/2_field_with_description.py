"""
Field descriptions provide additional information about individual model fields.
They help developers understand the purpose and expected values of each field in
automatically generated API documentation.
"""
from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(
        description="Name of the Product", 
        examples=['Laptop']
    )
    price: float = Field(
        gt=0,
        description="Price of the product"
    )
    quantity: int = Field(
        ge=1,
        description="Available product quantity"
    )
product = Product(
    name="Laptop",
    price=85000,
    quantity=5
)

print(product)
