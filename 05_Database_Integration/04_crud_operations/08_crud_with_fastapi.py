"""
CRUD with FastAPI refers to implementing Create, Read, Update, and Delete database operations through HTTP API endpoints using FastAPI and SQLAlchemy.

It allows frontend applications, mobile applications, or external clients to communicate with the backend and perform database operations.
"""

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import (
    DeclarativeBase, 
    Mapped, 
    mapped_column,
    Session, 
    sessionmaker
)

from pydantic import BaseModel, ConfigDict

#Database connection
DATABASE_URL="sqlite:///./crud_capstone.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

#Base Class
class Base(DeclarativeBase):
    pass

#Database Model
class User(Base): 
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True, 
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    age: Mapped[int] = mapped_column(
        nullable=False
    )

#Create database table 
Base.metadata.create_all(bind=engine)


#Pydantic schema

class UserCreate(BaseModel):
    name: str
    email: str
    age: int

class UserResponse(BaseModel):
    id: int
    name: str 
    email: str
    age: int

    model_config =ConfigDict(from_attributes=True)

class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None


#FastAPI Application
app = FastAPI(
    title="CRUD Operations API", 
    description="User CRUD operations using FastAPI and SQLAlchemy", 
    version="1.0.0"
)

#Database Dependency
"""
Database Dependency = A mechanism to create, provide, and manage database sessions for API requests.
"""

def get_db():
    db =SessionLocal()
    try:
        yield db
    finally:
        db.close()


#Create Users 
@app.post("/users/", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate, db: Session =Depends(get_db)):
    existing_user = db.scalars(
        select(User).where(User.email == user.email)
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered."
        )
    new_user = User(**user.model_dump())

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

#Read all users
@app.get("/users/", response_model=list[UserResponse])
def read_users(db: Session = Depends(get_db)):

    statement = select(User)

    users = db.scalars(statement).all()

    return users

#Get user by ID

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


#Update User
@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    existing_user = db.scalar(
        select(User).where(
            User.email == user_data.email,
            User.id != user_id
        )
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    user.name = user_data.name
    user.email = user_data.email
    user.age = user_data.age

    db.commit()
    db.refresh(user)

    return user

#Partial Update
@app.patch("/users/{user_id}", response_model=UserResponse)
def partial_update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    update_data = user_data.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing_user = db.scalar(
            select(User).where(
                User.email == update_data["email"],
                User.id != user_id
            )
        )

        if existing_user:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)

    return user

#Delete User
@app.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {
        "message": "User deleted successfully"
    }
