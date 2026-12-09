"""
Demostrates how to define and retrieve a single dynamic value from a URL
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id: int): 
    return{
        "message": "User retrieved Successfully", 
        "user_id": user_id
    }
