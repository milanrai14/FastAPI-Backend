#Define the structure of users

from pydantic import BaseModel
from roles import UserRole

class User(BaseModel):
    id: int
    username: str 
    email: str 
    role: UserRole

"""
In a real application, this model would be replaced or supplemented with a SQLAlchemy database model.
"""