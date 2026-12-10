"""
Complex nested models represent deeply structured data containing multiple
models, lists, and relationships between differnt objects.
"""

from pydantic import BaseModel

class Address(BaseModel): 
    city: str 
    country: str 

class Customer(BaseModel): 
    name: str 
    email: str
    address: Address

class Product(BaseModel): 
    name: str 
    price: float

class Order(BaseModel):
    order_id: int 
    customer: Customer
    products: list[Product]


order = Order(
    order_id=101,
    customer={
        "name": "Milan",
        "email": "milan@example.com",
        "address": {
            "city": "Itahari",
            "country": "Nepal"
        }
    },
    products=[
        {"name": "Laptop", "price": 85000},
        {"name": "Mouse", "price": 1500}
    ]
)

print(order)
print(order.customer.address.city)