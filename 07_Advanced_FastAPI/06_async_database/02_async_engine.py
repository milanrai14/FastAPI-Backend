"""An asynchronous engine is responsible for establishing and managing 
asynchronous connections between FastAPI and the database.

In SQLAlchemy, we use create_async_engine() to create an asynchronous database
 engine.
"""
from sqlalchemy.ext.asyncio import create_async_engine

DATABASE_URL = "mysql+asyncmy://root:password@localhost:3306/mydatabase"

engine = create_async_engine(
    DATABASE_URL,
    echo=True
)
"""
Why do we need an async engine?

It manages asynchronous database connections and allows SQLAlchemy to execute 
database operations without blocking the event loop while waiting for I/O.
"""