"""
Basic FastAPI application and defines API routes(endpoints) that handle incoming HTTP requests.
"""

#Import FastAPI class
from fastapi import FastAPI

#Create FastAPI application
app = FastAPI()

#Root endpoint
@app.get("/")
def home(): 
    return{
        "message": "Welcome to FastAPI",
        "status": "Application is running"
    }

#About endpoint 
@app.get("/about")
def about(): 
    return{
        "application": "FastAPI Fundamentals", 
        "description": "My first FastAPI application"
    }

#User endpoint
@app.get("/user")
def get_user(): 
    return{
        "id": 1, 
        "name": "Milan", 
        "email": "milan@example.com"
    }