"""
Default values allow a Pydantic model to assign predefined values to fields
when the user does not provide them.
"""
from pydantic import BaseModel

class User(BaseModel): 
    username: str 
    email: str 
    is_active: bool = True
    role: str = "user"
    age:int = 18

user = User(
    username="Milan", 
    email="milan@gmail.com"
)
print(user)