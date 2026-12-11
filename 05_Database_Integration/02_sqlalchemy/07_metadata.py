"""
Metadata is a collection of information about the database structure.
It stores details about tables, columns, constraints, indexes, and other schema objects
defined throught SQLAlchemy

In SQLALchemy ORM, metadata is available through:
Base.metadata
"""
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

#Define Base
class Base(DeclarativeBase): 
    pass

#define User Model 
class User(Base): 
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150))


#Access Metadata
metadata = Base.metadata

#Display table names
print("Database Tables: ", metadata.tables.keys())