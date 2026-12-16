from fastapi import FastAPI, Depends

from models import User
from permissions import Permission

from dependencies import (
    get_current_user,
    require_permission
)

app = FastAPI(title="Permission Based Access Control API")


# View current profile
@app.get("/profile")
def profile(
    current_user: User = Depends(get_current_user)
):

    return {
        "username": current_user.username,
        "email": current_user.email,
        "permissions": current_user.permissions
    }


# Create product
@app.post("/products")
def create_product(
    current_user: User = Depends(
        require_permission(Permission.PRODUCT_CREATE)
    )
):

    return {
        "message": "Product created successfully",
        "created_by": current_user.username
    }


# Read products
@app.get("/products")
def get_products(
    current_user: User = Depends(
        require_permission(Permission.PRODUCT_READ)
    )
):

    return {
        "products": [
            "Laptop",
            "Mobile",
            "Keyboard"
        ]
    }


# Update product
@app.put("/products/{product_id}")
def update_product(
    product_id: int,
    current_user: User = Depends(
        require_permission(Permission.PRODUCT_UPDATE)
    )
):

    return {
        "message": "Product updated successfully",
        "product_id": product_id,
        "updated_by": current_user.username
    }


# Delete product
@app.delete("/products/{product_id}")
def delete_product(
    product_id: int,
    current_user: User = Depends(
        require_permission(Permission.PRODUCT_DELETE)
    )
):

    return {
        "message": "Product deleted successfully",
        "product_id": product_id,
        "deleted_by": current_user.username
    }


# Delete user
@app.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    current_user: User = Depends(
        require_permission(Permission.USER_DELETE)
    )
):

    return {
        "message": "User deleted successfully",
        "user_id": user_id
    }


@app.get("/")
def home():
    return {
        "message": "Permission Based Access Control API"
    }