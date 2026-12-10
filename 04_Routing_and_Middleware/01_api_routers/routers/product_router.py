from fastapi import APIRouter

router = APIRouter()

products = [
    {"id": 1, "name": "Laptop", "price": 80000},
    {"id": 2, "name": "Mobile", "price": 30000}
]

@router.get("/products")
def get_products(): 
    return {
        "message": "All products",
        "data": products
    }


@router.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"message": "Product not found"}