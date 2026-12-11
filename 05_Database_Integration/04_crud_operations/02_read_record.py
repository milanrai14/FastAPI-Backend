"""
Read Record is a database operation used to retrieve existing records from a database table without modifying or deleting them.

For example, displaying all registered users on an admin dashboard.
Important methods
- select(): Constructs a SQL SELECT statement.
- session.scalars(): Executes a statement and extracts ORM objects.
- all(): Returns all matching records.
- first(): Returns the first matching record.
"""

from sqlalchemy import String, create_engine, select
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
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

#Read all records 
def read_users():
    with SessionLocal() as session:
        statement = select(User)

        users = session.scalars(statement).all()

        for user in users:
            print(
                f"ID: {user.id}", 
                f"Name: {user.name}", 
                f"Email: {user.email}",
                f"Age: {user.age}"
            )

if __name__ == "__main__":
    read_users()

"""
Explanation
1. select(User) creates a query to retrieve users.
2. session.scalars(statement) executes the query and returns ORM objects.
3. .all() retrieves all matching records.
4. The for loop displays each user's information.
Expected result: All existing users are displayed
"""