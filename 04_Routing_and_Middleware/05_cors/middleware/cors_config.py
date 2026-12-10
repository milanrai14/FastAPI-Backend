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


"""
Parameter	        Definition
CORSMiddleware  	FastAPI/Starlette middleware for handling CORS.
allow_origins	    Specifies which origins are allowed.
allow_credentials	Allows credentials such as cookies and supported authentication information.
allow_methods	    Specifies allowed HTTP methods.
allow_headers	    Specifies which request headers are allowed.
"""