
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

from hashing import hash_password, verify_password

app = FastAPI(title="Password Hashing API")


# Temporary in-memory user storage
users = {}


# Request schema
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Register a user
@app.post("/register")
def register(user: UserCreate):

    if user.email in users:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    hashed_password = hash_password(user.password)

    users[user.email] = {
        "username": user.username,
        "email": user.email,
        "password": hashed_password
    }

    return {
        "message": "User registered successfully",
        "email": user.email
    }


# Login a user
@app.post("/login")
def login(user: UserLogin):

    stored_user = users.get(user.email)

    if not stored_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        user.password,
        stored_user["password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    return {
        "message": "Login successful",
        "username": stored_user["username"]
    }


@app.get("/")
def home():
    return {"message": "Password Hashing API"}
