
# 02 - Background Tasks in FastAPI

## Overview

Background Tasks in FastAPI allow applications to execute additional operations after returning an HTTP response to the client.

They help improve API responsiveness by allowing time-consuming operations to run in the background without making the client wait for their completion.

FastAPI provides the `BackgroundTasks` class to register and execute background functions.

## Learning Objectives

- Understand the concept of Background Tasks.
- Implement basic background tasks in FastAPI.
- Execute multiple background tasks.
- Pass parameters to background task functions.
- Integrate Background Tasks with Dependency Injection.
- Implement email notification using background tasks.

## Folder Structure

```text
02_Background_Tasks/
│
├── 01_background_task.py
├── 02_multiple_background_tasks.py
├── 03_background_task_with_parameters.py
├── 04_background_task_with_dependencies.py
├── 05_email_notification_task.py
│
└── README.md
```

## Topics Covered

### 1. Basic Background Task
**File:** `01_background_task.py`

Learn how to create and execute a simple background task using FastAPI's `BackgroundTasks` class.

Key concepts:
- BackgroundTasks
- Task functions
- `add_task()`
- Response handling

### 2. Multiple Background Tasks
**File:** `02_multiple_background_tasks.py`

Learn how to register and execute multiple background functions within a single API endpoint.

Key concepts:
- Multiple task registration
- Task execution order
- Reusing BackgroundTasks

### 3. Background Tasks with Parameters
**File:** `03_background_task_with_parameters.py`

Learn how to pass dynamic values and multiple arguments to background task functions.

Key concepts:
- Function parameters
- Dynamic arguments
- `add_task()` with multiple arguments

### 4. Background Tasks with Dependencies
**File:** `04_background_task_with_dependencies.py`

Learn how to integrate FastAPI Dependency Injection with background tasks to retrieve and pass required information.

Key concepts:
- `Depends()`
- Dependency Injection
- User information retrieval
- Passing dependency values to background functions

### 5. Email Notification Background Task
**File:** `05_email_notification_task.py`

Learn how to implement email notifications using background tasks and Python's built-in email libraries.

Key concepts:
- `smtplib`
- `EmailMessage`
- SMTP configuration
- Email notification
- Background email execution

## Important Concepts

| Concept | Description |
|---|---|
| `BackgroundTasks` | FastAPI class for managing background tasks. |
| `add_task()` | Registers a function for background execution. |
| Task Function | Function executed after the response is sent. |
| `Depends()` | Provides dependency injection in FastAPI. |
| `smtplib` | Python library for sending emails using SMTP. |
| `EmailMessage` | Creates and manages email messages. |

## How Background Tasks Work

1. Client sends an HTTP request.
2. FastAPI processes the request.
3. Background tasks are registered using `add_task()`.
4. FastAPI returns the HTTP response.
5. Registered background functions execute after the response is sent.

## Basic Example

```python
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

def send_notification(username: str):
    print(f"Notification sent to {username}")

@app.post("/register")
def register_user(
    username: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(
        send_notification,
        username
    )

    return {
        "message": "User registered successfully"
    }
```

## Running the Application

Navigate to the respective Python file and execute:

```bash
uvicorn 01_background_task:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Important Notes

- Background tasks execute after FastAPI sends the response.
- Multiple background tasks can be registered in one endpoint.
- Background functions can accept positional and keyword arguments.
- BackgroundTasks can be combined with FastAPI Dependency Injection.
- Synchronous background functions run in a thread pool; asynchronous functions can also be used.
- BackgroundTasks are suitable for small operations such as notifications, logging, and simple email sending.
- For heavy, distributed, or reliable long-running jobs, consider dedicated task queues such as Celery.

## Learning Outcome

After completing this module, you should be able to implement background task execution in FastAPI, register multiple tasks, pass dynamic parameters, integrate dependencies, and build practical notification workflows.
