"""
A function dependency is a reusable function that can accept parameters, perform
operations, and return values to API endpoints.

Dependencies can also receive query parameter and other dependencies.
"""
from fastapi import FastAPI, Depends

app = FastAPI(title="Dependency With Function")

#Function Dependency 
def pagination(skip: int = 0, limit:int = 12):
    return{
        "skip": skip, 
        "limit": limit
    }

@app.get("/products")
def get_products(pagination_data: dict = Depends(pagination)):
    return{
        "message": "Products fetched successfully", 
        "pagination": pagination_data
    }

@app.get("/users")
def get_users(pagination_data: dict = Depends(pagination)):
    return {
        "message": "Users fetched successfully",
        "pagination": pagination_data
    }