"""
Startup and shutdown events are lifecycle events that allow us to execute functions when
the FastAPI application starts and stops

Traditionally, FastAPI provide @app.on_event("startup") and
@app.on_event("shutdown") decorators.

These decorators are now deprecated in favor of the lifespan approach, but they are useful to understand when reading older projects.
"""
from fastapi import FastAPI

app = FastAPI(title="Startup and Shutdown")

@app.on_event("startup")
async def startup_event():
    print("Application is starting...")
    print("Initializing application resources...")


@app.on_event("shutdown")
async def shutdown_event():
    print("Application is shutting down...")
    print("Cleaning up application resources...")

@app.get("/")
async def home():
    return {
        "message": "FastAPI application is running"
    }
