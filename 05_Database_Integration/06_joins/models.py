"""
Let's create two SQLAlchemy models that we will reuse in the 
examples
"""

"""
SQLAlchemy models for User, Order, and Product.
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

    # One User can have multiple Orders
    orders: Mapped[list["Order"]] = relationship(
        back_populates="user"
    )


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    # Relationship with User
    user: Mapped["User"] = relationship(
        back_populates="orders"
    )

    # Relationship with Product
    product: Mapped["Product"] = relationship(
        back_populates="orders"
    )


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    # One Product can appear in multiple Orders
    orders: Mapped[list["Order"]] = relationship(
        back_populates="product"
    )
