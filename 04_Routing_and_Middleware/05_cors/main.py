from fastapi import FastAPI
from middleware.cors_config import configure_cors

app = FastAPI(title="CORS Configuration Example")

#Configure CORS
configure_cors(app)


@app.get("/")
def home():
    return {
        "message": "FastAPI CORS Example"
    }


@app.get("/users")
def get_users():
    return {
        "users": ["Milan", "Sajan", "Serin", "Sajwal"]
    }