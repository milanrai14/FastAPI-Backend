import time

from starlette.middleware.base import BaseHTTPMiddleware

class CustomMiddleware(BaseHTTPMiddleware): 
    async def dispatch(self, request, call_next):
        #Before request reaches endpoint 
        start_time = time.time()

        print(f"Request Method: {request.method}")
        print(f"Request URL: {request.url}")

        # Process request 
        response = await call_next(request)

        #After endpoint return response
        process_time = time.time() -start_time

        response.headers["X-Process-Time"] = str(process_time)
        print(f"Processing Time: {process_time:.4f} seconds")

        return response