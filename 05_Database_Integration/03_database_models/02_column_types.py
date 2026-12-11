"""
Column Types specify what kind of data can be stored in a database column.

SQLAlchemy provides different data types for storing strings, integers, numbers, dates,
and other values.

Important column types
SQLAlchemy Type	        Purpose     	               Example
Integer             	Whole numbers	                100
String(100)         	Variable-length text	        Milan
Text	                Longer text	                    Description
Float	                Floating-point numbers	        99.5
Numeric(10, 2)	        Precise decimal numbers	        1200.50
Boolean	                True or false               	True
Date	                Date values                 	2026-12-11
DateTime	            Date and time	                2026-12-11 10:30
Time	                Time values	                    10:30:00
LargeBinary	            Binary data	File                 bytes
JSON	                JSON data	                    {"city": "Nepal"}
"""
from sqlalchemy import (create_engine, Integer, String, Text, Float, Boolean, Date, DateTime, JSON)

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine("sqlite:///company.db")

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

    description: Mapped[str] = mapped_column(Text)

    price: Mapped[float] = mapped_column(Float)

    available: Mapped[bool] = mapped_column(Boolean)

    # Nullable columns
    created_date: Mapped[Date | None] = mapped_column(Date, nullable=True)

    created_at: Mapped[DateTime | None] = mapped_column(DateTime, nullable=True)

    details: Mapped[dict | None] = mapped_column(JSON, nullable=True)

Base.metadata.create_all(engine)