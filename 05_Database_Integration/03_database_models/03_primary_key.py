"""
A Primary Key is a column or combination of columns that uniquely identifies every record
in a database table.

Important properties:
- Each record must have a unique primary key.
- A primary key cannot contain NULL values.
- A table can have only one primary key constraint, although it can contain multiple columns.

"""

from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine("sqlite:///company.db")

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(String(100))

Base.metadata.create_all(engine)