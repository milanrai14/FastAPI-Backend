#Create endpoints with different role restrictions

from fastapi import FastAPI, Depends

from models import User
from roles import UserRole
from dependencies import (get_current_user, require_role)

app = FastAPI(title="Role Based Access Control API")

#Any authenticarted user
@app.get("/profile")
def profile(current_user: User = Depends(get_current_user)):
    return{
        "message": "Profile accessed successfully", 
        "user": current_user
    }

#Admin only 
@app.get("/admin/dashboard")
def admin_dashboard(current_user: User = Depends(require_role([UserRole.ADMIN]))):
    return {
        "message": "Welcome to Admin Dashboard", 
        "user": current_user.username
    }

#Admin and Manager
@app.post("/products")
def create_product(current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER]))):
    return {
        "message": "Product created successfully", 
        "user": current_user.username
    }

#Admin, Manager and Employee
@app.get("/products")
def get_products(
    current_user: User = Depends(
        require_role([
            UserRole.ADMIN,
            UserRole.MANAGER,
            UserRole.EMPLOYEE
        ])
    )
):

    return {
        "message": "Product list",
        "products": [
            "Laptop",
            "Mobile",
            "Keyboard"
        ]
    }

@app.get("/")
def home():
    return {
        "message": "RBAC API"
    }