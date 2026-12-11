"""
A Database Dependency in FastAPI is a reusable dependency that provides a database
session to API endpoints.

FastAPI uses its dependency injection system(Depends) to provide the session to the
endpoint and ensure it is closed afterward.
"""

from fastapi import FastAPI, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

#Create FastAPI application
app = FastAPI()

#Create database engine
engine = create_engine("sqlite:///company.db")

#Create session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit =False
)

#database dependency 
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally: 
        db.close()

# API endpoint
@app.get("/users")
def get_users(db: Session = Depends(get_db)):

    return {"message": "Database session provided successfully!"}