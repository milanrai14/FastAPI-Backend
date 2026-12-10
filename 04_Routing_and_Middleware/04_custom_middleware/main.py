from fastapi import FastAPI
from middleware.custom_middleware import CustomMiddleware

app = FastAPI()

# Register custom middleware
app.add_middleware(CustomMiddleware)


@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI"
    }


@app.get("/users")
def get_users():
    return {
        "users": ["Milan", "Sajan", "Serin"]
    }