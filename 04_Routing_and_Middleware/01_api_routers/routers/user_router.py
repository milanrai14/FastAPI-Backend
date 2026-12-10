from fastapi import APIRouter

router = APIRouter()

users = [
    {"id": 1, "name": "Milan"},
    {"id": 2, "name": "Sajan"},
]

@router.get("/users")
def get_users():
    return{
        "messages": "All users", 
        "data": users
    }

@router.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    return {"message": "User not found."}