from fastapi.middleware.cors import CORSMiddleware

def configure_cors(app):
    app.add_middleware(
        CORSMiddleware, 

        #Allowed frontend origins 
        allow_origins=[
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ], 

        #Allow cookies and credentials
        allow_credentials=True,

        #Allowed HTTP methods
        allow_methods = ["GET", "POST", "PUT", "DELETE"], 

        #Allowed request headers
        allow_headers = ["*"]
    )