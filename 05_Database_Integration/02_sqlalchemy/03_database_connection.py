"""
A Database Connection represents an active communication channel between a Pythpn applicatoin and a database.

SQLAlchemy uses the engine to obtain database connections.
"""
from sqlalchemy import create_engine, text

# Create database engine
engine = create_engine("sqlite:///company.db")

# Establish database connection
with engine.connect() as connection:

    # Execute SQL query
    result = connection.execute(
        text("SELECT sqlite_version()")
    )

    # Display result
    print("SQLite Version:", result.scalar())

print("Connection closed successfully!")