"""
Model Configuration refers to defining addtional settings and behaviors fro an ORM
model using SQlAlchemy's __table_args__ and __mapper_agrs__.

These configuration help control table properties, contraints, indexes and ORM mapping behavior.
"""
from sqlalchemy import (
    create_engine,
    String,
    CheckConstraint,
    Index
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine("sqlite:///company.db")

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

    price: Mapped[float]

    __table_args__ = (
        CheckConstraint("price >= 0", name="check_price"),
        Index("ix_product_name", "name"),
    )

    __mapper_args__ = {
        "eager_defaults": True
    }

Base.metadata.create_all(engine)