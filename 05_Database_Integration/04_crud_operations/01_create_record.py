"""
Create Record is a database operation used to insert new records (rows) into an existing database table.

For example, when a user registers on a website, their name, email, and age are stored in the database.

Important methods
Method	            Definition
session.add()	    Adds a new object to the session.
session.add_all()	Adds multiple objects to the session.
session.commit()	Saves the transaction.
session.refresh()	Reloads the object's database value
"""

from sqlalchemy import String, create_engine
from sqlalchemy.orm import(
    DeclarativeBase, 
    Mapped, 
    mapped_column, 
    sessionmaker
)

#Database connection
engine = create_engine("sqlite:///./crud.db", echo=True)

class Base(DeclarativeBase):
    pass


# Database model
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)


Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


# CREATE RECORD
def create_user():
    with SessionLocal() as session:
        new_user = User(
            name="Milan",
            email="milan@gmail.com",
            age=22
        )

        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        print("User created successfully!")
        print("ID:", new_user.id)
        print("Name:", new_user.name)
        print("Email:", new_user.email)


if __name__ == "__main__":
    create_user()
