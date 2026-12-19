"""
A custom exception handler is a function that catches a particular exception 
and returend a customixed HTTP response
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

class UserNotFoundException(Exception):
    pass

@app.exception_handler(UserNotFoundException)
async def user_exception_handler(
    request: Request,
    exc: UserNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={"message": "User not found"}
    )