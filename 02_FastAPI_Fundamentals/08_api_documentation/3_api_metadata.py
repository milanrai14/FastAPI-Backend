"""
API metadata refers to additional information that describes an API, such as its title, 
description, version, contact details, licence information and available tags. 

In FastAPI, metadata helps developers understand the purpose, ownership, and 
organization of an API. This information is included in the autimatically generated OpernAPI Documnetaion.

"""

from fastapi import FastAPI

app = FastAPI(
    title="Student Management API",

    description="""
    ## Student Management System

    This API allows developers to:
    - Create student records.
    - Retrieve student information.
    - Update student details.
    - Delete student records.
    """,

    version="1.0.0",

    contact={
        "name": "API Support Team",
        "email": "support@example.com",
        "url": "https://example.com/contact"
    },

    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    },

    openapi_tags=[
        {
            "name": "Students",
            "description": "Operations related to student records."
        },
        {
            "name": "Courses",
            "description": "Operations related to courses."
        }
    ]
)

@app.get("/", tags=["Students"])
def home():
    return {"message": "Student API is running"}

@app.get("/students", tags=["Students"])
def get_students():
    return {"students": ["Milan", "Ram", "Hari"]}

@app.get("/courses", tags=["Courses"])
def get_courses():
    return {"courses": ["Python", "Java", "Database"]}
