from fastapi import FastAPI, Depends, HTTPException, status

from schemas import UserCreate, UserLogin, Token
from security import hash_password, verify_password
from jwt_handler import create_access_token
from dependencies import users, get_current_user

app = FastAPI(title="JWT Authentication API")

#User registration
@app.post("/register")
def register(user: UserCreate):
    if user.email in users:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )
    users[user.email] = {
        "id": user.email,
        "username": user.username,
        "email": user.email,
        "password": hash_password(user.password)
    }

    return {
        "message": "Registration successful"
    }