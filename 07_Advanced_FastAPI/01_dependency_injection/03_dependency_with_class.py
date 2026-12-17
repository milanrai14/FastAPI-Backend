"""
A class dependency is a dependcy implemented using a Python class instead of a
normal funciton.
FastAPI Creats an instance of the class and injects it into the endpoint. The class
constructor(__init__) defines the parameters that FastAPI needs to provide.
"""
from fastapi import FastAPI, Depends

app = FastAPI(title="Dependency wiith Class")

class ProductFilter:
    def __int__(self, keyword: str = "", category: str = "", skip: int = 0, limit: int = 10):
        self.keyword = keyword
        self.category = category
        self.skip = skip
        self.limit = limit

    # Method 1: Search products
    def search_products(self):
        return f"Searching for: {self.keyword}"

    # Method 2: Filter products
    def filter_products(self):
        return f"Filtering category: {self.category}"

    # Method 3: Pagination
    def pagination(self):
        return {
            "skip": self.skip,
            "limit": self.limit
        }

    # Method 4: Get all filter parameters
    def get_filters(self):
        return {
            "keyword": self.keyword,
            "category": self.category,
            "skip": self.skip,
            "limit": self.limit
        }

@app.get("/products")
def get_products(filters: ProductFilter = Depends(ProductFilter)):

    return {
        "search": filters.search_products(),
        "category": filters.filter_products(),
        "pagination": filters.pagination(),
        "all_filters": filters.get_filters()
    }