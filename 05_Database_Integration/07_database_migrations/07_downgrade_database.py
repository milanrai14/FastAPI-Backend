"""
Database downgrade means reversing previously applied migratiions to return the 
database to an earlier schema version.

For example, you added an email column, but now you want to remove it 
def downgrade():
    op.drop_column("users", "email")

Run this command:
alembic downgrade -1

# Reverse the latest migration
alembic downgrade -1

# Go back to a specific revision
alembic downgrade abc123

# Reverse all migrations
alembic downgrade base


Note: Downgrading can cause data loss. For example, removing a column also removes the values stored in that column.
"""
