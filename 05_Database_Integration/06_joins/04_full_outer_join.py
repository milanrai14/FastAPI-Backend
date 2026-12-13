"""
A FULL OUTER JOIN returns all records from both tables.
It includes:
- Matching records from both tables.
- Unmatched records from the left table.
- Unmatched records from the right table.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import User, Order
from database import engine

with Session(engine) as session:
    statement = (
        select(User, Order)
        .join(
            Order,
            User.id == Order.user,
            full=True
        )
    )
    results = session.execute(statement).all()

    for user, order in results:
        print(
            user.username if user else "No user",
            order.product if order else "No order"
        )