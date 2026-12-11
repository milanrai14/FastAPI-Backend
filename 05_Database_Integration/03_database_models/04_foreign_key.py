"""
A Foreign Key is a column that references a primary key or other unique candidate key 
in another table.

It establish a relationship between database tables and helps maintain referential
integrity.

Example
Suppose we have two tables:
- Users
- Addresses
Each address belongs to a user.
"""

from sqlalchemy import create_engine, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine("sqlite:///company.db")

class Base(DeclarativeBase): 
    pass

class User(Base): 
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

class Address(Base):
    __tablename__ = "addresses"

    id: Mapped[int] = mapped_column(primary_key=True)

    city: Mapped[str] = mapped_column(String(100))

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

Base.metadata.create_all(engine)