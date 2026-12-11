"""
An Engine is the central object in SQLAlchemy that manages database connectivity. It
provides the configuration and connection pool used to commnicate with a database.

The engine is generally created once and reused throughout the application.
"""

from sqlalchemy import create_engine

#Create SQLite database engine
engine = create_engine(
    "sqlite:///company.db",
    echo=True
)

print("Database engine created successfully")

"""
Displays a confirmation message.

Important
 Creating an engine does not necessarily establish a physical database connection immediately. SQLAlchemy generally connects lazily when a connection is first requested.

Purpose: Learn how to configure an engine for database communication
"""