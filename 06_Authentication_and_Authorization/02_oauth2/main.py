from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pwdlib import PasswordHash
import secrets

from schemas import UserCreate, Token
from dependencies import (
    active_tokens,
    get_current_user
)

app = FastAPI(title="OAuth2 Authentication API")

password_hash = PasswordHash.recommended()

# Temporary user storage
users = {}


# Register user
@app.post("/register")
def register(user: UserCreate):

    if user.username in users:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    users[user.username] = {
        "username": user.username,
        "password": password_hash.hash(user.password)
    }

    return {
        "message": "Registration successful"
    }


# OAuth2 token endpoint
@app.post("/token", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    user = users.get(form_data.username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    if not password_hash.verify(
        form_data.password,
        user["password"]
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    # Generate an opaque random token
    access_token = secrets.token_urlsafe(32)

    active_tokens[access_token] = user["username"]

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Protected endpoint
@app.get("/users/me")
def get_profile(
    current_user: dict = Depends(get_current_user)
):

    return {
        "message": "Authenticated successfully",
        "user": current_user
    }


@app.get("/")
def home():
    return {"message": "OAuth2 Authentication API"}