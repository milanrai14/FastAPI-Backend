"""
Multiple path parameters allow an API to identifty resources using more than one dynamic URL value.
"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}/orders/{order_id}")
def get_user_order(user_id: int, order_id: int): 
    return{
        "user_id": user_id,
        "order_id": order_id
    }