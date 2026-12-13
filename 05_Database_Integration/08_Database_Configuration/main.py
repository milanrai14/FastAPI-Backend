
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import get_db, engine, Base
from models import User


app = FastAPI(
    title="SQLite Database Integration",
    description="FastAPI with SQLAlchemy and SQLite",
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

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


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

    return user
