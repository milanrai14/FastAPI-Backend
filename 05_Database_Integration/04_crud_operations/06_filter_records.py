"""
Filtering Records is a database operation used to retrieve records that statisfy specific
conditions.
It allows application to search for specific information based on column values.
For example, retrieve users whose age is greater than 20 or whose name is Milan.

Important methods
Method      	Definition
where()	        Adds conditions to a SQL statement.
filter()	    Filters records using ORM query conditions.
filter_by()	    Filters using keyword arguments.
like()	        Performs pattern matching.
in_()       	Matches values against a collection.
order_by()  	Sorts the results.
"""
from sqlalchemy import String, create_engine, select, and_, or_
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


#Filter records 
def filter_users():
    with SessionLocal() as session:

        #Filter by exact name
        statement = select(User).where(
            User.name == "Milan"
        )

        users = session.scalars(statement).all()
        print("\nUsers with name Milan:")
        for user in users:
            print(user.name, user.email)

        #Filter by age
        statement = select(User).where(
            User.age > 20
        )

        users = session.scalars(statement).all()

        print("\nUsers older than 20:")
        for user in users:
            print(user.name, user.age)

        # Multiple conditions using AND
        statement = select(User).where(
            and_(
                User.age >= 18,
                User.age <= 30
            )
        )

        users = session.scalars(statement).all()

        print("\nUsers between 18 and 30:")
        for user in users:
            print(user.name, user.age)

        #Filter using OR
        statement = select(User).where(
            or_(
                User.name == "Milan",
                User.name == "Ram"
            )
        )

        users = session.scalars(statement).all()

        print("\nMilan or Ram:")
        for user in users:
            print(user.name)

        # Partial name matching
        statement = select(User).where(
            User.name.like("%Mil%")
        )

        users = session.scalars(statement).all()

        print("\nNames containing Mil:")
        for user in users:
            print(user.name)

if __name__ == "__main__":
    filter_users()