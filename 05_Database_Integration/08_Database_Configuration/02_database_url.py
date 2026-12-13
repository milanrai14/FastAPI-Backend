"""
A Database URL, also called a database connection string, is a specially formatted string
that provides SQLAlchemy with the information required to connect to a database.

It specifies the database type, driver, username, password, host, port, and database name.

Database URL Structure:
dialect+driver://username:password@host:port/database_name
"""

from config import (
    DATABASE_USER, 
    DATABASE_PASSWORD,
    DATABASE_HOST, 
    DATABASE_PORT,
    DATABASE_NAME
)
DATABASE_URL = (
    f"postgresql+psycopg://"
    f"{DATABASE_USER}:{DATABASE_PASSWORD}"
    f"@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
)

print(DATABASE_URL)