from fastapi import APIRouter

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("/")
def get_products():
    return {"message": "All products."}

@router.get("/{product_id}")
def get_product(product_id: int):
    return {
        "message": "Product details",
        "product_id": product_id
    }