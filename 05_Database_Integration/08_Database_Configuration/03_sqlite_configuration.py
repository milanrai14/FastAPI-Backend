"""
SQLite Configuration is the process of establishing and managing a connection betweenn a
Python application and an SQLite database using SQLAlchemy.

SQLite is a lightweight, serverless relational database management system that stores the
entire database in a local file instead of requiring a separate database server.

For example, a FastAPI application can store user information in users.db
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

#SQLite database URL
DATABASE_URL="sqlite:///./users.db"

#Create database engine
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}, 
    echo=True
)

# Create session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Base class for ORM models
class Base(DeclarativeBase):
    pass