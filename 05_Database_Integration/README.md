# 05. Database Integration with FastAPI

## Overview

This module focuses on integrating relational databases with **FastAPI** using SQL, SQLAlchemy ORM, database models, CRUD operations, relationships, joins, and database migrations.

The goal is to understand how FastAPI applications communicate with databases, manage records, establish relationships between tables, and handle database schema changes.

## Learning Objectives

- Understand SQL fundamentals and relational databases.
- Connect Python applications to databases.
- Understand SQLAlchemy ORM and database sessions.
- Create database models using SQLAlchemy.
- Implement CRUD operations with FastAPI.
- Understand one-to-one, one-to-many, and many-to-many relationships.
- Perform SQL joins using SQLAlchemy.
- Manage database schema changes using Alembic.
- Configure SQLite and PostgreSQL databases.

---

## Folder Structure

```text
05_Database_Integration/
│
├── 01_SQL_Fundamentals/
│   ├── 01_database_connection.py
│   ├── 02_create_database.py
│   ├── 03_create_table.py
│   ├── 04_insert_data.py
│   ├── 05_select_data.py
│   ├── 06_update_data.py
│   ├── 07_delete_data.py
│   ├── 08_where_clause.py
│   ├── 09_order_by_limit.py
│   ├── 10_aggregate_functions.py
│   └── 11_group_by_having.py
│
├── 02_SQLAlchemy/
│   ├── 01_sqlalchemy_introduction.py
│   ├── 02_engine_creation.py
│   ├── 03_database_connection.py
│   ├── 04_session_creation.py
│   ├── 05_session_management.py
│   ├── 06_declarative_base.py
│   ├── 07_metadata.py
│   ├── 08_create_tables.py
│   └── 09_database_dependency.py
│
├── 03_Database_Models/
│   ├── 01_basic_model.py
│   ├── 02_column_types.py
│   ├── 03_primary_key.py
│   ├── 04_foreign_key.py
│   ├── 05_unique_constraint.py
│   ├── 06_nullable_default.py
│   ├── 07_indexing.py
│   └── 08_model_configuration.py
│
├── 04_CRUD_Operations/
│   ├── 01_create_record.py
│   ├── 02_read_record.py
│   ├── 03_update_record.py
│   ├── 04_delete_record.py
│   ├── 05_get_record_by_id.py
│   ├── 06_filter_records.py
│   ├── 07_pagination.py
│   └── 08_crud_with_fastapi.py
│
├── 05_Relationships/
│   ├── 01_one_to_one.py
│   ├── 02_one_to_many.py
│   ├── 03_many_to_many.py
│   ├── 04_relationship_configuration.py
│   ├── 05_back_populates.py
│   ├── 06_cascade_operations.py
│   └── 07_relationship_loading.py
│
├── 06_Joins/
│   ├── 01_inner_join.py
│   ├── 02_left_outer_join.py
│   ├── 03_right_outer_join.py
│   ├── 04_full_outer_join.py
│   ├── 05_multiple_table_join.py
│   ├── 06_join_with_relationships.py
│   └── 07_join_with_fastapi.py
│
├── 07_Database_Migrations/
│   ├── 01_migration_introduction.py
│   ├── 02_alembic_setup.py
│   ├── 03_alembic_configuration.py
│   ├── 04_initial_migration.py
│   ├── 05_autogenerate_migration.py
│   ├── 06_upgrade_database.py
│   ├── 07_downgrade_database.py
│   ├── 08_migration_history.py
│   └── alembic/
│       ├── env.py
│       ├── script.py.mako
│       └── versions/
│           └── .gitkeep
│
├── 08_Database_Configuration/
│   ├── 01_environment_variables.py
│   ├── 02_database_url.py
│   ├── 03_sqlite_configuration.py
│   ├── 04_postgresql_configuration.py
│   └── 05_connection_pooling.py
```

---

## 01. SQL Fundamentals

Learn the fundamentals of Structured Query Language (SQL) and understand how to interact with relational databases.

| File                        | Description                               |
| --------------------------- | ----------------------------------------- |
| `01_database_connection.py` | Connect Python to a database.             |
| `02_create_database.py`     | Create a new database.                    |
| `03_create_table.py`        | Create database tables.                   |
| `04_insert_data.py`         | Insert records into tables.               |
| `05_select_data.py`         | Retrieve records using SELECT.            |
| `06_update_data.py`         | Modify existing records.                  |
| `07_delete_data.py`         | Delete records from tables.               |
| `08_where_clause.py`        | Filter records using WHERE.               |
| `09_order_by_limit.py`      | Sort and limit query results.             |
| `10_aggregate_functions.py` | Use COUNT, SUM, AVG, MIN, and MAX.        |
| `11_group_by_having.py`     | Group records and filter grouped results. |

**Key Concepts:**

- SQL statements
- DDL and DML
- Database and table creation
- Data insertion, retrieval, updating, and deletion
- Filtering and sorting
- Aggregate functions

## 02. SQLAlchemy

Understand SQLAlchemy and how Object Relational Mapping (ORM) allows Python objects to interact with relational databases.

| File                            | Description                                            |
| ------------------------------- | ------------------------------------------------------ |
| `01_sqlalchemy_introduction.py` | Introduction to SQLAlchemy ORM.                        |
| `02_engine_creation.py`         | Create a database engine.                              |
| `03_database_connection.py`     | Establish database connections.                        |
| `04_session_creation.py`        | Create SQLAlchemy sessions.                            |
| `05_session_management.py`      | Manage sessions and transactions.                      |
| `06_declarative_base.py`        | Define a declarative base class.                       |
| `07_metadata.py`                | Understand database metadata.                          |
| `08_create_tables.py`           | Create tables using SQLAlchemy.                        |
| `09_database_dependency.py`     | Integrate database sessions with FastAPI dependencies. |

**Key Concepts:**

- ORM
- SQLAlchemy Engine
- Database Connection
- Session and Session Lifecycle
- DeclarativeBase
- Metadata
- Database Dependency Injection

## 03. Database Models

Learn how to represent database tables as Python classes using SQLAlchemy models.

| File                        | Description                                    |
| --------------------------- | ---------------------------------------------- |
| `01_basic_model.py`         | Create a basic database model.                 |
| `02_column_types.py`        | Understand SQLAlchemy column types.            |
| `03_primary_key.py`         | Define primary key constraints.                |
| `04_foreign_key.py`         | Establish foreign key constraints.             |
| `05_unique_constraint.py`   | Enforce unique values.                         |
| `06_nullable_default.py`    | Configure nullable and default values.         |
| `07_indexing.py`            | Create database indexes.                       |
| `08_model_configuration.py` | Configure database models and table arguments. |

**Key Concepts:**

- SQLAlchemy Models
- Columns and Data Types
- Primary Keys
- Foreign Keys
- Unique Constraints
- Nullable and Default Values
- Database Indexing

## 04. CRUD Operations

CRUD represents the four fundamental operations used to manage database records.

| Operation | Description                |
| --------- | -------------------------- |
| Create    | Insert new records.        |
| Read      | Retrieve existing records. |
| Update    | Modify existing records.   |
| Delete    | Remove records.            |

| File                      | Description                                          |
| ------------------------- | ---------------------------------------------------- |
| `01_create_record.py`     | Create new database records.                         |
| `02_read_record.py`       | Retrieve database records.                           |
| `03_update_record.py`     | Update existing records.                             |
| `04_delete_record.py`     | Delete database records.                             |
| `05_get_record_by_id.py`  | Retrieve records using their ID.                     |
| `06_filter_records.py`    | Filter records using conditions.                     |
| `07_pagination.py`        | Implement database pagination.                       |
| `08_crud_with_fastapi.py` | Implement CRUD operations through FastAPI endpoints. |

**Key Concepts:**

- Create, Read, Update, Delete
- SQLAlchemy Queries
- Database Transactions
- Filtering and Searching
- Pagination
- CRUD API Endpoints

## 05. Relationships

Understand how multiple database tables are connected through relationships.

| File                               | Description                            |
| ---------------------------------- | -------------------------------------- |
| `01_one_to_one.py`                 | Implement one-to-one relationships.    |
| `02_one_to_many.py`                | Implement one-to-many relationships.   |
| `03_many_to_many.py`               | Implement many-to-many relationships.  |
| `04_relationship_configuration.py` | Configure ORM relationships.           |
| `05_back_populates.py`             | Establish bidirectional relationships. |
| `06_cascade_operations.py`         | Manage cascading database operations.  |
| `07_relationship_loading.py`       | Understand lazy and eager loading.     |

**Key Concepts:**

- One-to-One Relationship
- One-to-Many Relationship
- Many-to-Many Relationship
- Foreign Key Relationships
- Relationship Configuration
- Back Populates
- Cascade Operations
- Lazy and Eager Loading

## 06. Joins

Learn how to retrieve related information from multiple database tables using SQL joins and SQLAlchemy.

| File                            | Description                                                  |
| ------------------------------- | ------------------------------------------------------------ |
| `01_inner_join.py`              | Retrieve matching records from both tables.                  |
| `02_left_outer_join.py`         | Retrieve all left table records and matching right records.  |
| `03_right_outer_join.py`        | Retrieve all right table records and matching left records.  |
| `04_full_outer_join.py`         | Retrieve matching and non-matching records from both tables. |
| `05_multiple_table_join.py`     | Join multiple database tables.                               |
| `06_join_with_relationships.py` | Perform joins using ORM relationships.                       |
| `07_join_with_fastapi.py`       | Implement joins in FastAPI endpoints.                        |

**Key Concepts:**

- INNER JOIN
- LEFT OUTER JOIN
- RIGHT OUTER JOIN
- FULL OUTER JOIN
- Multiple Table Joins
- ORM Joins

*Note: RIGHT and FULL OUTER JOIN support depends on the database engine. SQLite, for example, supports RIGHT and FULL OUTER JOIN in recent versions.*

## 07. Database Migrations

Learn how to manage database schema changes using Alembic.

| File                           | Description                        |
| ------------------------------ | ---------------------------------- |
| `01_migration_introduction.py` | Understand database migrations.    |
| `02_alembic_setup.py`          | Install and initialize Alembic.    |
| `03_alembic_configuration.py`  | Configure Alembic settings.        |
| `04_initial_migration.py`      | Understand initial migrations.     |
| `05_autogenerate_migration.py` | Generate migrations automatically. |
| `06_upgrade_database.py`       | Apply database migrations.         |
| `07_downgrade_database.py`     | Roll back database migrations.     |
| `08_migration_history.py`      | View migration history.            |

**Key Concepts:**

- Database Schema Migration
- Alembic
- Migration Scripts
- Autogenerate
- Upgrade and Downgrade
- Migration History

### Common Alembic Commands

```bash
# Initialize Alembic
alembic init alembic

# Generate migration
alembic revision --autogenerate -m "create users table"

# Apply migrations
alembic upgrade head

# Roll back one migration
alembic downgrade -1

# Display migration history
alembic history

# Display current migration
alembic current
```

## 08. Database Configuration

Learn how to configure and manage database connections for different development environments.

| File                             | Description                             |
| -------------------------------- | --------------------------------------- |
| `01_environment_variables.py`    | Manage environment variables.           |
| `02_database_url.py`             | Configure database connection URLs.     |
| `03_sqlite_configuration.py`     | Configure SQLite databases.             |
| `04_postgresql_configuration.py` | Configure PostgreSQL databases.         |
| `05_connection_pooling.py`       | Understand database connection pooling. |

**Key Concepts:**

- Environment Variables
- Database URLs
- SQLite

## Technologies Used

| Technology | Purpose                               |
| ---------- | ------------------------------------- |
| Python     | Backend programming language          |
| FastAPI    | REST API development                  |
| SQL        | Database query language               |
| SQLAlchemy | Object Relational Mapping             |
| SQLite     | Lightweight relational database       |
| PostgreSQL | Relational database management system |
| Alembic    | Database schema migrations            |
| Pydantic   | Request and response validation       |
| uv         | Python package and project management |

## Learning Progress

- [ ] SQL Fundamentals
- [ ] SQLAlchemy
- [ ] Database Models
- [ ] CRUD Operations
- [ ] Relationships
- [ ] Joins
- [ ] Database Migrations
- [ ] Database Configuration

## Learning Approach

This module follows a practical, step-by-step learning approach. Each Python file focuses on a specific database concept with examples and implementation exercises.

The learning progression moves from basic SQL queries to advanced database integration with FastAPI.

## Author

**Milan Rai**

BSc (Hons) Computing | Backend Development | AI/ML Engineering

## License

This project is intended for educational and learning purposes.
