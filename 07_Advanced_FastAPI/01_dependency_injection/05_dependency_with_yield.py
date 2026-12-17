"""
A yield dependency is a dependency that uses Python's yield keyword to provide a
resource before an endpoint executes and perform cleanup after the endpoint finishes.
It is commonly used for:
- Database sessions.
- Opening and closing files.
- Managing connections.
- Acquiring and releasing resources.

"""
from fastapi import FastAPI, Depends

app = FastAPI(title="Dependency With Yield")
()


# Dependency with yield
def get_database():

    db = {
        "connection": "Database connected",
        "status": "active"
    }

    try:
        print("Database connection opened")

        yield db

    finally:
        print("Database connection closed")


# API endpoint
@app.get("/users")
def get_users(
    db: dict = Depends(get_database)
):
    return {
        "message": "Users fetched successfully",
        "database": db
    }
