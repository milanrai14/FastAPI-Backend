from fastapi import FastAPI
from routers.user_router import router as user_router
from routers.product_router import router as product_router 

app = FastAPI(
    title="API Router Example", 
    description="Learning FastAPI APIRouter", 
    version="1.0.0"
)

#Register routers 
app.include_router(user_router)
app.include_router(product_router)

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}