"""
A basic request body allows a client to send data to FastAPI endpoint. 
FastAPI can receive JSON data using Python type annotaions and process it inside the endpoint
function.

For simple request bodies, we can use the Body() function.
"""

from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/create-user")
async def create_user(username: str = Body(), email: str = Body(), age: int = Body()): 
    return{
        "message": "User Created successfully",
        "user": {
            "username": username, 
            "email": email,
            "age":age
        }
    }