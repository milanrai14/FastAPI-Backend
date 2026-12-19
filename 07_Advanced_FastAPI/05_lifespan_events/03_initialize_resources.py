"""
Resource initialization means preparing and loading the resources that an application
needs before it starts handling requests.

Examples include:
- creating database connection pools
- loading machine learning models
- initializing cache systems
- establishing external API clients.
- Loading configuration settings.

We can use the lifespan context manager to initialize these resources.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Initialize resources during startup
    print("Initializing application resources...")

    app.state.database = {
        "status": "connected",
        "database": "my_database"
    }

    app.state.cache = {
        "status": "initialized"
    }

    print("Database initialized")
    print("Cache initialized")

    yield

    # Shutdown section
    print("Application is shutting down...")

app = FastAPI(lifespan=lifespan)

@app.get("/resources")
async def get_resources():

    return {
        "database": app.state.database,
        "cache": app.state.cache
    }