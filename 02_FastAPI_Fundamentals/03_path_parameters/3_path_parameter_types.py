#Path parameter types specifiy the expected data type of values extracted from a URL
#FastAPI suppory Python types as int, float, str, and bool.

from fastapi import FastAPI

app = FastAPI()

@app.get("/products/{product_id}")
def get_product(product_id: int):
    return {
        "product_id": product_id,
        "type": "integer"
    }


@app.get("/categories/{category_name}")
def get_category(category_name: str):
    return {
        "category_name": category_name,
        "type": "string"
    }


@app.get("/prices/{price}")
def get_price(price: float):
    return {
        "price": price,
        "type": "float"
    }