"""
Optional query parameters allow clients to provide addition information without making it mandatory

"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/prodcts")
def get_products(category: str = "all", limit: int= 10, search: str | None = None): 
    return{
        "category": category,
        "limit": limit,
        "search": search
    }

"""
Explanation:
- category="all": Uses all when no category is provided.
- limit=10: Uses 10 as the default limit.
- search: str | None = None: Allows the search parameter to be omitted or set to None.
"""