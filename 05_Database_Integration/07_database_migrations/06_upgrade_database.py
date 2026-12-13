"""
Database upgrade means applying pending migration scripts to our database.

For example, we generated a migration to add an email column, but our database does not contain column yet.

Run this command
alembic upgrade head

This applies all pending migrations uo to the latest version.
# Apply all pending migrations
alembic upgrade head

# Apply one migration
alembic upgrade +1

# Upgrade to a specific revision
alembic upgrade abc123
"""