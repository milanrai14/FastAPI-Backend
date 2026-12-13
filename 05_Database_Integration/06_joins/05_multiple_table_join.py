"""
A multiple table JOIN is used to combine data from three or more tables using
their relationship or matching columns.

Imagine an e-commerce application with three tables:
1. Users
2. Orders
3. Products
"""
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import User, Order, Product
from database import engine

with Session(engine) as session:
    statement = (
        select(
            User.username, 
            Order.id, 
            Product.name
        )
        .join(Order, User.id == Order.user_id)
        .join(Product, Order.product_id == Product.id)    
    )

    results = session.execute(statement).all()

    for username, order_id, product_name in results:
        print(username, order_id, product_name)