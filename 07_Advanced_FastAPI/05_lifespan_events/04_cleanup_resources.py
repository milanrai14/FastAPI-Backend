"""
Resource cleanup is the process of releasing resources when an application shuts down.

It helps prevent unnecessary resource usage, connection leaks, and unfinished 
operations. 

Examples include:
- Closing database connections.
- Closing HTTP clients.
- Releasing file handles.
- Shutting down background workers.
- Releasing other allocated resources.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    print("Initializing resources...")

    app.state.database = {
        "status": "connected"
    }

    app.state.cache = {
        "status": "active"
    }

    print("Resources initialized")

    try:
        yield

    finally:
        # Shutdown / Cleanup
        print("Cleaning up resources...")

        app.state.database["status"] = "disconnected"
        app.state.cache["status"] = "closed"

        print("Database connection closed")
        print("Cache resource released")


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {
        "message": "Application is running"
    }
