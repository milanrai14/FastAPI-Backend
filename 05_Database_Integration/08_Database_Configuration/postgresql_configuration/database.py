"""
This file establishes the connection between the FastAPI application and PostgreSQL. It also creates the SQLAlchemy engine, session factory, declarative base class, and database dependency.
"""
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import create_engine, URL

from config import (
    DATABASE_USER,
    DATABASE_PASSWORD,
    DATABASE_HOST,
    DATABASE_PORT,
    DATABASE_NAME
)
# Construct database URL safely
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DATABASE_USER,
    password=DATABASE_PASSWORD,
    host=DATABASE_HOST,
    port=DATABASE_PORT,
    database=DATABASE_NAME
)

# Create PostgreSQL engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Create session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# Base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass


# Database dependency for FastAPI
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
