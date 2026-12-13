"""
A RIGHT OUTER JOIN returns all records from the right table and matching
records from the left table.

If there is no matching record in the left table, its columns contain NULL.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import User, Order
from database import engine

with Session(engine) as session:
    statement = (
        select(User, Order)
        .join_from(
            Order, 
            User, 
            User.id == Order.user_id, 
            isouter=True, 
            full=False
        )
    )
    results = session.execute(statement).all()

    for user, order in results:
        print(
            user.username if user else "No user",
            order.product
        )
