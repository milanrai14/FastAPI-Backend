"""
A custom error response is a structured response created by developers to
provide consistent and meaningful error information to API clients.
"""
from fastapi.responses import JSONResponse

def custom_error_response(
    message: str,
    error_code: str
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": {
                "code": error_code,
                "message": message
            }
        }
    )