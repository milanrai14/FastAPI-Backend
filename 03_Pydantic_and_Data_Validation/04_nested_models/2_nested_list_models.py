"""
Nested list models allow a Pydantic model to contain a list of other Pydantic
model objects. They are useful when an object has multiple related records.

"""

from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: float

class Order(BaseModel):
    order_id: int
    products: list[Product]

order = Order(
    order_id=101,
    products=[
        {
            "name": "Laptop",
            "price": 85000
        },
        {
            "name": "Mouse",
            "price": 1500
        },
        {
            "name": "Keyboard",
            "price": 2500
        }
    ]
)

print(order)

for product in order.products:
    print(product.name, product.price)
