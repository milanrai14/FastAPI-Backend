"""
This file contains a simple authentication dependency.
"""
from fastapi import Header, HTTPException

def verify_token(
        authorization: str | None = Header(default=None)
):
    if authorization != "Bearer my-secret-token":
        raise HTTPException(status_code=401, detail="Invalid or missing authentication token")
    return{"username": "Milan"}

"""
- Header() extracts the Authorization header.
- The function checks whether the provided token matches the expected token.
- HTTPException returns an HTTP 401 Unauthorized error if authentication fails.
- If valid, it returns the authenticated user's information.
"""