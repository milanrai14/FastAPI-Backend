"""
Migration history is the record of all database schema changes managed by Alembic.

Alembic maintains migration revision IDs to track which migrations have already been applied.

Important commands:
1. Check migration history
=> alembic history
Displays the available migration scripts and their revision relationships.

2. Check current database revision
=> alembic current

Display the migration revision currently applied to your database.

3. Display migration history with details.
=> alembic history --verbose

4. Display the latest migration version
=> alembic heads

"""