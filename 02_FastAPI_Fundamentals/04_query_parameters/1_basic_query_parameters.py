"""
Demostrates how to receive query parameters in a FastAPI endpoint.
"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/products")
def get_products(category: str, limit: int): 
    return{
        "category": category, 
        "limit": limit
    }

"""
Explanation:
- category: str: Receives the category from the query string.
- limit: int: Receives the maximum number of products.
- FastAPI identifies these as query parameters because they are not declared in the URL path.
"""