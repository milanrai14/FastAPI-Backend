"""
A LEFT OUTER JOIN returns all records from the left table and matching
records from the left table and matching records from the right table.

If there is no matching record in the right table, its columns contains NULL in the SQL
result.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import User, Order
from database import engine

with Session(engine) as session:
    statement = (
        select(User, Order)
        .outerjoin(Order, User.id == Order.user_id)
    )

    results = session.execute(statement).all()

    for user, order in results:
        if order:
            print(user.username, order.product)
        else:
            print(user.username, "No orders")