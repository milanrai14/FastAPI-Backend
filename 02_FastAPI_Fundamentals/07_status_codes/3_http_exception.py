"""
HTTP exception handling in FastAPI is used to return appropriate HTTP error responses
when something goes wrong during request processing.

FastAPI provides the HTTPException class to raise errors with a specific HTTP status code 
and descriptive error message.

For example, if a client requests a user who does not exist, the API can raise a 404 Not 
Found exception instead of returning an ordinary success response.
"""
from fastapi import FastAPI, HTTPException, status

app = FastAPI()


# Sample User Data
users = {
    1: {
        "username": "milan",
        "email": "milan@example.com"
    },
    2: {
        "username": "ram",
        "email": "ram@example.com"
    }
}


# Get User by ID
@app.get("/users/{user_id}")
async def get_user(user_id: int):

    if user_id not in users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return {
        "message": "User retrieved successfully",
        "user": users[user_id]
    }


# Create User
@app.post("/users/{user_id}")
async def create_user(user_id: int):

    if user_id in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists"
        )

    return {
        "message": "User can be created"
    }