"""
Let's create two SQLAlchemy models that we will reuse in the 
examples
"""
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import (
    DeclarativeBase, 
    Mapped,
    mapped_column,
    relationship
)

class Base(DeclarativeBase):
    pass

class User(Base): 
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50))

    orders: Mapped[list["Order"]] = relationship(
        back_populates="user"
    )

class Order(Base): 
    __tablename__ = "orders"

    id:Mapped[int] = mapped_column(primary_key=True)
    product: Mapped[str] = mapped_column(String(100))

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    user: Mapped["User"] = relationship(
        back_populates="orders"
    )