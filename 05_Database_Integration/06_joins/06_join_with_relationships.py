"""
JOIN with relationships uses SQLAlchemy's relationship() configuration to connect tables without manually specifying the foreign key condition
"""


from sqlalchemy.orm import Session
from sqlalchemy import select
from database import engine
from models import User, Order


def join_with_relationship():

    with Session(engine) as session:

        stmt = (
            select(User, Order)
            .join(User.orders)
        )

        results = session.execute(stmt).all()

        for user, order in results:
            print(
                f"User: {user.username}, "
                f"Product: {order.product}"
            )


if __name__ == "__main__":
    join_with_relationship()
