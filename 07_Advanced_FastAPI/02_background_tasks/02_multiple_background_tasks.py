"""
Multiple background tasks allow FastAPI to execute more than one background function
after returning a response.

For example, after a user registers, the application might need to:
-Send a welcome email
-Send an SMS notification
-Generate a user activity log
"""

from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

def send_email(email: str): 
    print(f"Email sent to {email}")

def send_sms(phone: str):
    print(f"SMS set to {phone}")

def create_log(username: str):
    print(f"Activity log created for {username}")

@app.post("/register")
def register(username: str, email: str, phone: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email)
    background_tasks.add_task(send_sms, phone)
    background_tasks.add_task(create_log, username)

    return{
        "message": "Registertion Successfull"
    }