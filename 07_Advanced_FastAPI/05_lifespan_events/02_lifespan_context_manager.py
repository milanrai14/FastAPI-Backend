"""
A lifespan context manager is a modern FastAPI mechanism used to manage startup and
shutdown operations with a single asynchronous context manager.

It uses Python's asynccontextmanager decorator and the yield statement.
- Code before yield executes during startup.
- Code after yield executes during shutdown.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    print("Application is starting...")
    print("Lifespan startup completed")

    yield

    # Shutdown
    print("Application is shutting down...")
    print("Lifespan cleanup completed")

app = FastAPI(lifespan=lifespan) #Register Lifespan


@app.get("/")
async def home():
    return {
        "message": "Application is running with lifespan"
    }
