
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import Base, engine, get_db
from models import User


app = FastAPI(
    title="FastAPI PostgreSQL Integration",
    description="PostgreSQL database configuration using SQLAlchemy",
    version="1.0.0"
)


# Create database tables
Base.metadata.create_all(bind=engine)


# Create a new user
@app.post("/users")
def create_user(
    username: str,
    email: str,
    db: Session = Depends(get_db)
):

    user = User(
        username=username,
        email=email
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )


# Retrieve all users
@app.get("/users")
def get_users(
    db: Session = Depends(get_db)
):

    users = db.query(User).all()

    return users


# Retrieve a user by ID
@app.get("/users/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user
