from fastapi.security import OAuth2AuthorizationCodeBearer

oauth2_scheme = OAuth2AuthorizationCodeBearer(
    tokenUrl="token"
)
"""
What does tokenUrl="token" mean?

It tells FastAPI that clients can obtain a token from the /token endpoint.

OAuth2PasswordBearer extracts the Bearer token from the Authorization header. It does not verify the token itself.
"""