from fastapi import APIRouter

router = APIRouter(
    prefix="/users", 
    tags=["Users"]
)

@router.get("/")
def get_users():
    return{"message": "All users"}

@router.get("/{user_id}")
def get_user(user_id: int):
    return{
        "message": "User details", 
        "user_id": user_id
    }

@router.post("/")
def create_user(name: str):
    return {
        "message": "User created",
        "name": name
    }