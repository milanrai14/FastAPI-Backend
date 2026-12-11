"""
Declarative Base is the foundation for defining ORM models in SQLAlchemy.
It allows developers to create Python classes that represent database tables.
In SQLAlchemy 2.0, we commonly use DeclarativeBse to define this foundation.
"""

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String

#define declarative base
class Base(DeclarativeBase):
    pass

#Define User model
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150), unique=True)

print("Declarative models defined successfully")