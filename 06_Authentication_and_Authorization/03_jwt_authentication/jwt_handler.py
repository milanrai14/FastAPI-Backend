#Generate and verify JWT access tokens 
import jwt

from datetime import datetime, timedelta, timezone
SECRET_KEY = "replace-this-with-a-secure-secret"
ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30

#Generate JWT access token
def create_access_token(data: dict):
    to_encode = data.copy() #Creates a copy of the original dictionary because we need to add aditional infromation to the token without modifying the original dictionary.

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({
        "exp": expire
    })

    token = jwt.encode(
        to_encode, 
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return token

#Verify and decode JWT
def verify_access_token(token: str):
    try:
        playload = jwt.decode(
            token, 
            SECRET_KEY, 
            algorithms= [ALGORITHM]
        )
        return playload
    except jwt.InvalidTokenError:
        return None

"""
- SECRET_KEY: Used to sign and verify the token.
- ALGORITHM: Defines the signing algorithm.
- exp: Defines the expiration time.
- jwt.encode(): Creates a signed token.
- jwt.decode(): Verifies and decodes the token.
"""