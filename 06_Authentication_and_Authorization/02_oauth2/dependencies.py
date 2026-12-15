#Extract and validates the token and identify the current user.

from fastapi import Depends, HTTPException, status

from oauth2 import oauth2_scheme

#Temporary token storage
active_tokens ={}

def get_current_user(token: str = Depends(oauth2_scheme)):
    username = active_tokens.get(token)

    if username is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token", 
            headers={"WWW-Authenticate": "Bearer"}
        )
    return {
        "username": username
    }