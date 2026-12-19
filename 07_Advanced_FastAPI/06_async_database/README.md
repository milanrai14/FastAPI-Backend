# 06 - Async Database with FastAPI

This module covers asynchronous database integration in FastAPI using **SQLAlchemy AsyncIO**. It focuses on non-blocking database operations, asynchronous sessions, CRUD operations, dependencies, and ORM relationships.

## 📂 Folder Structure

```text
06_async_database/
│
├── 01_sync_vs_async.py
├── 02_async_engine.py
├── 03_async_session.py
├── 04_asunc_crud_operation.py
├── 05_async_dependencies.py
├── 06_async_relationships.py
│
├── database.py
├── models.py
├── schemas.py
│
└── README.md
```

## 📚 Topics Covered

### 1. Sync vs Async (`01_sync_vs_async.py`)
- Understanding synchronous and asynchronous execution.
- Difference between blocking and non-blocking operations.
- Using `async`, `await`, and `asyncio`.
- Understanding concurrency in database operations.

### 2. Async Engine (`02_async_engine.py`)
- Creating asynchronous database engines.
- Using SQLAlchemy `create_async_engine()`.
- Configuring database connection URLs.
- Understanding connection pooling.

### 3. Async Session (`03_async_session.py`)
- Understanding `AsyncSession`.
- Creating sessions using `async_sessionmaker()`.
- Managing database sessions.
- Using asynchronous context managers.

### 4. Async CRUD Operations (`04_asunc_crud_operation.py`)
- Create: Insert new records.
- Read: Retrieve existing records.
- Update: Modify existing records.
- Delete: Remove records.
- Using asynchronous SQLAlchemy methods.

### 5. Async Dependencies (`05_async_dependencies.py`)
- Integrating database sessions with FastAPI.
- Using `Depends()` for dependency injection.
- Creating reusable database dependencies.
- Managing session lifecycle with `yield`.

### 6. Async Relationships (`06_async_relationships.py`)
- Understanding ORM relationships.
- Implementing One-to-Many relationships.
- Using `relationship()` and `back_populates`.
- Loading relationships with `selectinload()`.

## ⚙️ Supporting Files

| File | Description |
|---|---|
| `database.py` | Configures the async engine, session factory, and declarative base. |
| `models.py` | Defines database tables using SQLAlchemy ORM. |
| `schemas.py` | Defines Pydantic schemas for request validation and response serialization. |

## 🛠️ Technologies & Dependencies

- Python
- FastAPI
- SQLAlchemy (AsyncIO)
- MySQL
- AsyncMy
- Pydantic
- asyncio

### Install Dependencies

Using `uv`:

```bash
uv add fastapi sqlalchemy asyncmy pydantic[email] uvicorn
```

## 🔑 Important Concepts

| Concept | Purpose |
|---|---|
| `create_async_engine()` | Creates an asynchronous database engine. |
| `AsyncSession` | Handles asynchronous database interactions. |
| `async_sessionmaker()` | Creates asynchronous session instances. |
| `async def` | Defines asynchronous functions. |
| `await` | Waits for asynchronous operations. |
| `Depends()` | Injects database sessions into API endpoints. |
| `selectinload()` | Eagerly loads related database records. |
| `commit()` | Saves database changes. |
| `refresh()` | Reloads an ORM object's database state. |

## 🎯 Learning Objectives

By completing this module, you will understand how to:

- Integrate asynchronous databases with FastAPI.
- Configure SQLAlchemy AsyncIO.
- Perform asynchronous CRUD operations.
- Manage database sessions efficiently.
- Implement dependency injection for database connections.
- Handle relationships between database models.
- Build scalable and concurrent backend applications.

---

**Learning Focus:** Async Database Integration | SQLAlchemy AsyncIO | FastAPI | MySQL