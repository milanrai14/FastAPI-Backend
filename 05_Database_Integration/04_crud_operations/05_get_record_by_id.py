"""
Get Record by ID is a database retrieval operation used to find and return a specfic record
using its primary key.

For example, if we have 100 users, but we only want the information of the user whose ID
is 5, we use this operation

Important Method
session.get(Model, primary_key) retrives a particular ORM object using its primary key.
"""

from sqlalchemy import String, create_engine
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column, sessionmaker)

engine = create_engine("sqlite:///./crud.db", echo=True)

class Base(DeclarativeBase): 
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)

Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(bind=engine)

#Get Record by ID


def get_user_by_id(user_id: int):
    with SessionLocal() as session: 
        user = session.get(User, user_id)

        if user in None:
            print("User not found")
            return

        print("User found!")
        print("ID: ", user.id)
        print("Name: ", user.name)
        print("Email: ", user.email)
        print("Age: ", user.age)

if __name__ == "__main__":
    get_user_by_id(1)
