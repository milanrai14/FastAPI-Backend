"""
A Basic Model is a Python class that represents a database tables. It defines the table name 
and its columns
"""
from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

#Create database engine
engine = create_engine("sqlite:///company.db")

#Create Base class
class Base(DeclarativeBase): 
    pass

#Define User Model
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150))

# Create table
Base.metadata.create_all(engine)

print("User table created successfully!")