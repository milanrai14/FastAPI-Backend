"""
A custom HTTP Exception is a developer-defined exception that extends 
HTTPException to handle specifc application errors with predefined status codes and 
messages.
"""
from fastapi import HTTPException

class UserNotFoundException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=404,
            detail="User not found"
        )