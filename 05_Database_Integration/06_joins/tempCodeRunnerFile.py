from sqlalchemy.orm import Session
from database import engine
from models import User, Order

def insert_data():
    with Session(engine) as session:
        # Create users
        user1 = User(username="Milan")
        user2 = User(username="Ram")
        user3 = User(username="Shyam")

        # Add users to session
        session.add_all([user1, user2, user3])

        # Generate user IDs
        session.flush()

        # Create orders using user IDs
        order1 = Order(
            product="Laptop",
            user_id=user1.id
        )

        order2 = Order(
            product="Mobile",
            user_id=user1.id
        )

        order3 = Order(
            product="Keyboard",
            user_id=user2.id
        )

        order4 = Order(
            product="Mouse",
            user_id=user3.id
        )

        # Add orders
        session.add_all([
            order1, order2, order3, order4
        ])

        # Save everything
        session.commit()

        print("Users and Orders inserted successfully!")


if __name__ == "__main__":
    insert_data()
