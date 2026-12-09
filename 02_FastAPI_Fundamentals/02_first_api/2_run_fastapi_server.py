"""
Runs the FastAPI application using Uvicorn, ans ASGI server that receives HTTP requests
and forwards them to the FastAPI application
"""

#Import import_module
from importlib import import_module

#Import the FastAPI application
app = import_module(
    "02_first_api.1_create_fastapi_app"
).app

#Import Uvicorn
import uvicorn

# Run the FastAPI server
if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=False
    )
