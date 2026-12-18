"""
An email notification background task is a task that sends an email after the API has
returned its response to the client. 

It is useful for:
-User registration confirmation
-Password reset notifications
-Order confirmation emails
-Payment confirmation emails
-Account activity notifications

For this example, we will simulate email sending using Python's built-in smtplib library 
"""
from fastapi import FastAPI, BackgroundTasks
import smtplib
from email.message import EmailMessage

app = FastAPI("Email Notification")

def send_email_notification(recipient: str, subject: str, body: str):
    sender = "youe_email@gmail.com"
    password = "your_app_password"

    message = EmailMessage()
    message["From"] = sender
    message["To"]= recipient
    message["Subject"] = subject

    message.set_content(body)

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as server:
        server.login(sender, password)

        server.send_message(message)
    print("Email notification sent successfully")

@app.post("/send-email")
def send_email(recipient: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(
        send_email_notification, 
        recipient, 
        "Welcome to Our Platform", 
        "Thank you for registeringv with us"
    )
    return {
        "message": "Email notification scheduled",
        "recipient": recipient
    }