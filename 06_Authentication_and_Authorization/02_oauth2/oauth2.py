from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="token"
)
"""
What does tokenUrl="token" mean?

It tells FastAPI that clients can obtain a token from the /token endpoint.

OAuth2PasswordBearer extracts the Bearer token from the Authorization header. It does not verify the token itself.
"""