from .services import create_user

def register_user(name, email):
    user = create_user(name, email)
    return {
        "message": "User created successfully",
        "name": user.name,
        "email": user.email
    }