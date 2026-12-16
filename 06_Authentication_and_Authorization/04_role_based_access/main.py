#Create endpoints with different role restrictions

from fastapi import FastAPI, Depends

from models import User
from roles import UserRole
from dependencies import (get_current_user, require_role)

app = FastAPI(title="Role Based Access Control API")

#Any authenticarted user
@app.get("/profile")
def profile(current_user: User = Depends(get_current_user)):
    return{
        "message": "Profile accessed successfully", 
        "user": current_user
    }