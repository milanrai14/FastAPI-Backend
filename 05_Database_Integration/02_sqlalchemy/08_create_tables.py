"""
Create tables to generating database tables from SQLAlchemy ORM model definions.

SQLAlcheemy provides:
Base.metadata.create_all(engine)

this creates all registered tables that do not already exist in the database.
"""

from sqlalchemy import String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

#Create engine
engine = create_engine("sqlite:///company.db", echo=True)
#Define Base
class Base(DeclarativeBase): 
    pass

#define User Model 
class User(Base): 
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150))


#Create database tables
Base.metadata.create_all(engine)

print("Database tables created successfully!")
