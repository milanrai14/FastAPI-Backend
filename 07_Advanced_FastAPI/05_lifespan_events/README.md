# 05 - Lifespan Events in FastAPI

## Overview

Lifespan events in FastAPI allow us to execute specific operations when an application starts and shuts down.

They are useful for managing application resources such as database connections, cache systems, machine learning models, external API clients, and background workers.

FastAPI provides the modern `lifespan` context manager using Python's `asynccontextmanager` and `yield` to manage the complete application lifecycle.

## Learning Objectives

By completing this module, you will understand:

- What application lifespan events are.
- The difference between startup and shutdown operations.
- How to use traditional startup and shutdown event decorators.
- How to implement the lifespan context manager.
- How to initialize application resources.
- How to clean up and release resources.
- How to store application-level resources using `app.state`.
- Why resource management is important in backend development.

## Project Structure

```text
05_Lifespan_Events/
│
├── 01_startup_and_shutdown.py
├── 02_lifespan_context_manager.py
├── 03_initialize_resources.py
├── 04_cleanup_resources.py
│
├── requirements.txt
└── README.md
```

## 1. Startup and Shutdown Events

**File:** `01_startup_and_shutdown.py`

### Definition

Startup and shutdown events allow developers to execute functions at specific stages of the FastAPI application's lifecycle.

- **Startup:** Executes when the application starts.
- **Shutdown:** Executes when the application stops.

### Topics Covered

- Understanding application startup.
- Understanding application shutdown.
- Using `@app.on_event("startup")`.
- Using `@app.on_event("shutdown")`.
- Executing initialization and cleanup functions.

**Note:** The traditional `on_event` decorators are deprecated. They are included here for learning purposes and understanding older FastAPI applications.

## 2. Lifespan Context Manager

**File:** `02_lifespan_context_manager.py`

### Definition

A lifespan context manager is the modern FastAPI approach for managing startup and shutdown operations within a single asynchronous context manager.

It uses:

- `asynccontextmanager`
- `yield`
- `FastAPI(lifespan=lifespan)`

### Topics Covered

- Importing `asynccontextmanager` from `contextlib`.
- Creating an asynchronous lifespan function.
- Executing startup operations before `yield`.
- Understanding the purpose of `yield`.
- Executing shutdown operations after `yield`.
- Registering the lifespan function with FastAPI.

### Important Concept

| Code | Purpose |
|---|---|
| Before `yield` | Startup operations |
| `yield` | Application runs and handles requests |
| After `yield` | Shutdown operations |

## 3. Initialize Resources

**File:** `03_initialize_resources.py`

### Definition

Resource initialization means preparing the resources required by an application before it starts handling incoming requests.

### Examples

- Initializing database connections.
- Loading machine learning models.
- Initializing cache systems.
- Creating external API clients.
- Loading application configurations.

### Topics Covered

- Initializing application resources during startup.
- Using `app.state` to store resources.
- Accessing initialized resources inside API endpoints.
- Understanding application-level resource management.

### Important Concept: `app.state`

`app.state` is used to store application-level objects and resources that can be accessed by different parts of the application.

Example:

```python
app.state.database = {
    "status": "connected"
}
```

## 4. Cleanup Resources

**File:** `04_cleanup_resources.py`

### Definition

Resource cleanup is the process of releasing resources when an application shuts down.

It helps prevent resource leaks and ensures that connections and other resources are properly released.

### Examples

- Closing database connections.
- Closing HTTP clients.
- Releasing file handles.
- Shutting down background workers.
- Releasing machine learning resources.

### Topics Covered

- Cleaning up resources during shutdown.
- Using `try` and `finally`.
- Releasing application resources.
- Understanding resource lifecycle management.
- Preventing resource leaks.

## Requirements

Create a `requirements.txt` file:

```txt
fastapi
uvicorn[standard]
```

Install dependencies using pip:

```bash
pip install -r requirements.txt
```

Or using uv:

```bash
uv add fastapi "uvicorn[standard]"
```

## Running the Application

Navigate to the `05_Lifespan_Events` directory.

Run an individual Python file using Uvicorn.

Example:

```bash
uvicorn 02_lifespan_context_manager:app --reload
```

Other examples:

```bash
uvicorn 01_startup_and_shutdown:app --reload

uvicorn 03_initialize_resources:app --reload

uvicorn 04_cleanup_resources:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

To observe shutdown operations, stop the Uvicorn server using `CTRL + C`.

## Startup vs Shutdown

| Startup | Shutdown |
|---|---|
| Executes when the application starts | Executes when the application stops |
| Initializes resources | Releases resources |
| Establishes database connections | Closes database connections |
| Loads machine learning models | Releases model resources |
| Prepares the application | Cleans up the application |

## Real-World Applications

Lifespan events are commonly used in:

1. **Database Management:** Establishing and closing database connections.
2. **AI/ML Applications:** Loading models during startup