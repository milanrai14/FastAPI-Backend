"""
A nested dependency is a dependency that depends on another dependency.

In FastAPI, one dependency can use Depends() to receive the result of another
dependency. FastAPI automatically resolves the dependency chain.
"""
from fastapi import FastAPI, Depends

app =FastAPI(title="Nested Dependency")

#First dependency
def get_username():
    return "Milan"

#Second dependency depends on the first 
def get_user_info(username: str = Depends(get_username)):
    return {
        "username": username,
        "role": "admin"
    }

#API endpoint
@app.get("/profile")
def get_profile(user: dict = Depends(get_user_info)):
    return {
        "message": "User profile fetched successfully", 
        "user": user
    }