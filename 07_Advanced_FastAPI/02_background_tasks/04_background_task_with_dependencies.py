"""
Background tasks with dependencies allow us to use FastAPI's Dependency Injection
system to obtain or prepare values before registering a background task.

For example, an application may need to retrieve user information from a dependency and 
then use that information in a background notification.
"""
from fastapi import FastAPI, BackgroundTasks, Depends

app = FastAPI()

def get_current_user():
    return{
        "username": "Milan", 
        "email": "milan@example.com"
    }

def send_welcome_notification(username: str, email: str):
    print(f"Welcome {username}")
    print(f"Notification sent to {email}")

@app.post("/welcome")
def welcome_user(background_tasks: BackgroundTasks, user: dict = Depends(get_current_user)):
    background_tasks.add_task(
        send_welcome_notification,
        user["username"], 
        user["email"]
    )
    return {
        "message": "Welcome notification scheduled", 
        "username": user["username"]
    }