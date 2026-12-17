"""
Router-level dependencies are dependencies applied to an entire APIRouter instead of
declaring them individually in every endpoint.
hey are useful when multiple endpoints require the same functionality, especially 
authentication, authorization, and request validation.
"""
from fastapi import (FastAPI, APIRouter, Depends, Header, HTTPException)

app = FastAPI(title="Router Level Dependencies")

#Authenticate dependency
def verify_token(
    token: str = Header(...)
):
    if token != "my-secret-token":
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token"
        )

    return token

# Create router with dependency
router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(verify_token)]
)

# First endpoint
@router.get("/dashboard")
def dashboard():
    return {
        "message": "Welcome to Admin Dashboard"
    }


# Second endpoint
@router.get("/users")
def get_users():
    return {
        "message": "Admin users fetched successfully"
    }

# Register router
app.include_router(router)