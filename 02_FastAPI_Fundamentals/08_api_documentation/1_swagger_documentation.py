"""
Swagger UI is an interactive API documentation interface that allows developers to
explore, understand, and test API endpoints directly from a web browser.

FastAPI automatically generates Swagger UI documentation at: 
http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Studnet Management API", 
    description="An API for managing student infromation.", 
    version="1.0.0"
)

class Student(BaseModel): 
    name: str
    age: int 
    email: str

@app.get("/")
def home():
    return {"message": "Welcome to Student API"}

@app.get("/students")
def get_students():
    return {"students": ["Milan", "Ram", "Hari"]}

@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "student": student
    }
