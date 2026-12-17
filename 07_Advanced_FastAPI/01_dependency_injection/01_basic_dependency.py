"""
Basic Dependency Injection is the process of creating a reusable function and injecting its
returned value into an API endpoint using FastAPI's Depends()

"""
from fastapi import FastAPI, Depends

app = FastAPI(title="Basic Dependency Injection")

#Dependency function
def get_message():
    return "Welcome to FastAPI Dependency Injection!"

#API endpoint 
@app.get("/")
def home(message: str = Depends(get_message)):
    return{
        "message":message
    }
