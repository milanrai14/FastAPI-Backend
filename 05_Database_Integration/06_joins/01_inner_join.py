"""
An INNER JOIN returns only the records that have matching values in both
tables.

In simple words, if a user has an order, we retrieve that user and their order. If there is no
matching order, that user is excluded.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import User, Order
from database import engine

with Session(engine) as session: 
    statement = (
        select(User, Order).join(Order, User.id == Order.user_id)
    )

    results = session.execute(statement).all()

    for user, order in results:
        print(
            user.username,
            order.product
        )
