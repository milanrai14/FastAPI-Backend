"""
An asynchronous session is used to communicate with the database and 
perform operations such as inserting, updating, deleting, and retrieving records.

SQLAlchemy provides AsyncSession for asynchronous database interactions.
"""
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker
)

from database import engine

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)