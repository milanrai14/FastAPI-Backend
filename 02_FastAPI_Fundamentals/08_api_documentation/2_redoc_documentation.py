"""
ReDoc is an API documentation tool that generates a clean, structured, and readable
documentation interface from an OpenAPI specificitaion.

Unlike Swagger UI, which focuses on interactive API testing, ReDoc focuses on presenting API documentation in an organized and developer-friendly format.

FastAPI automatically generates ReDoc documentation at:

http://127.0.0.1:8000/redoc
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Studnet Management API", 
    description="API documentation using ReDoc", 
    version="1.0.0", 
    redoc_url="/redoc"
)

class Student(BaseModel):
    name: str
    age: int
    email: str

@app.get("/students")
def get_students():
    return {
        "message": "Student records retrieved successfully"
    }

@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "data": student
    }
