from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to Python Backend",
        "status": "Running"
    }

@app.get("/users")
def get_users():
    return {
        "users": ["Milan", "Ram", "Hari"]
    }