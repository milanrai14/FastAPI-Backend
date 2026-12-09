"""
Status codes in FastAPI are used to specify the HTTP response status returned by an API endpoint. FastAPI provides the status_code parameter in route decorators to define the expected response status.

You can use the status module from FastAPI to access predefined HTTP status code constants instead of manually writing numerical values.
"""
from fastapi import FastAPI, status

app = FastAPI()


# Return 200 OK
@app.get("/users", status_code=status.HTTP_200_OK)
async def get_users():
    return {
        "message": "Users retrieved successfully"
    }


# Return 201 Created
@app.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user():
    return {
        "message": "User created successfully"
    }


# Return 204 No Content
@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    return None