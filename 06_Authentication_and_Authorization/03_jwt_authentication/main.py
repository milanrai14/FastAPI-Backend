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

#User login 
@app.post("/login", response_model=Token)
def login(user: UserLogin):
    stored_user = users.get(user.email)

    if not stored_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Invalid credentials"
        )

    if not verify_password(
        user.password,
        stored_user["password"]
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
        data={
            "sub": stored_user["id"]
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

# Get current authenticated user
@app.get("/users/me")
def get_profile(
    current_user: dict = Depends(get_current_user)
):

    return {
        "username": current_user["username"],
        "email": current_user["email"]
    }


# Protected endpoint
@app.get("/dashboard")
def dashboard(
    current_user: dict = Depends(get_current_user)
):

    return {
        "message": f"Welcome {current_user['username']}",
        "dashboard": "Authenticated users only"
    }

@app.get("/")
def home():
    return {"message": "JWT Authentication API"}