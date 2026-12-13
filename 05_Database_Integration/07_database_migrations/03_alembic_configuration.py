"""
Alembic configuration means connecting Alembic to your database and providing access
to our SQLAlchemy models.

There are two important configurations:
1. Database URL.
2. SQLALchemy metadata

Step 1: Configure database URL
inside alembic.ini:
sqlalchemy.url = sqlite:///./test.db

For Postgresql, we might use:
sqlalchemy.url = postgresql+psycopg://user:password@localhost/mydb

For a real project, avoid hardcoding database credentials. Load them from environment variables.
"""