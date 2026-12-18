"""
A basic background task executes one function after FastAPI sends the response to the clinet.
"""
from fastapi import FastAPI, BackgroundTasks
import time

app = FastAPI(
    title="Backgound Task"
)

def send_notification(username: str): 
    time.sleep(5)
    print(f"Notification sent to {username}")

@app.post("/register")
def register_user(username: str, background_task: BackgroundTasks):
    background_task.add_task(
        send_notification, username
    )
    return{
        "message": "User registered Successfully", 
        "username": username
    }