# Complete Alembic Workflow

This is the actual workflow you should remember when developing FastAPI applications.

## Database Migration Lifecycle

1. **Create SQLAlchemy Models**

   Define your database tables, columns, relationships, and constraints.

2. **Initialize Alembic**

   ```bash
   alembic init alembic
   ```

3. **Configure Alembic**

   Set the database URL and `target_metadata` in the Alembic configuration.

4. **Generate Migration**

   ```bash
   alembic revision --autogenerate -m "initial migration"
   ```

5. **Review Migration File**

   Check the generated `upgrade()` and `downgrade()` functions.

6. **Apply Migration**

   ```bash
   alembic upgrade head
   ```

7. **Check Migration History**

   ```bash
   alembic history
   alembic current
   ```

8. **Reverse Migration if Required**

   ```bash
   alembic downgrade -1
   ```
