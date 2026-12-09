"""
Query parameter validaiton ensures that incoming query values follow the required rules, such as maximum values. minimum values, and string length.
"""
from fastapi import FastAPI, Query
#Query: used to declares additional validation rules for query parameters.

app = FastAPI()

@app.get("/products")
def get_products(category: str = Query(min_length=3, max_length=30), limit:int =  Query(default=10, ge=1, le=100)): 
    return{
        "category" : category, 
        "limit": limit
    }

"""
Explanation:
- Query(): Declares additional validation rules for query parameters.
- min_length=3: Requires at least three characters.
- max_length=30: Allows a maximum of 30 characters.
- ge=1: Greater than or equal to 1.
"""