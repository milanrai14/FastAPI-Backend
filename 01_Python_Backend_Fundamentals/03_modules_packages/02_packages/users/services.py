from .models import User

def create_user(name, email):
    return User(name, email)