from pydantic import BaseModel

#Validate user registration data
class UserCreate(BaseModel):
    username: str 
    password: str 

#Defines the structure of the token type
class Token(BaseModel):
    access_token: str 
    token_type: str
