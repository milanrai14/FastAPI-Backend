"""
SQLAlchemy is a Python library that provides tools to interact with relational databases. It supports both:
1. SQL Toolkit: Allows developers to execute SQL queries directly through Python.
2. ORM (Object Relational Mapper): Allows developers to interact with database tables using Python classes and object
"""
from sqlalchemy import create_engine, text

#Create database engine 
engine =create_engine("sqlite:///company.db")

#Execute SQL query
with engine.connect() as connection: 
    result = connection.execute(
        text("SELECT sqlite_version()")
    )

    print("SQLint Version: ", result.scalar())

"""
- from sqlalchemy import create_engine, text: Imports the engine creation function and SQL expression constructor.
- create_engine(): Creates an engine configured to communicate with the database.
- "sqlite:///company.db": Specifies the SQLite database file.
- engine.connect(): Establishes a connection to the database.
- text(): Wraps a raw SQL statement so SQLAlchemy can execute it.
- connection.execute(): Executes the SQL statement.
- result.scalar(): Retrieves the first column of the first row.
- with: Automatically closes the connection when the block finishes.
"""