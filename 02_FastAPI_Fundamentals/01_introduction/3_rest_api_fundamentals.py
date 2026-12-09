
# REST API Fundamentals

# REST stands for Representational State Transfer.
# It is an architectural style used to design web APIs.

# HTTP Methods:

# GET     - Retrieve data
# POST    - Create new data
# PUT     - Update existing data
# PATCH   - Partially update existing data
# DELETE  - Remove data


# Example API Endpoints:

api_endpoints = {
    "GET": "/users",
    "POST": "/users",
    "GET ": "/users/1",
    "PUT": "/users/1",
    "PATCH": "/users/1",
    "DELETE": "/users/1"
}

for method, endpoint in api_endpoints.items():
    print(f"{method}: {endpoint}")


# Common HTTP Status Codes:

status_codes = {
    200: "OK - Request successful",
    201: "Created - Resource created",
    204: "No Content - Request successful without response body",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    500: "Internal Server Error"
}

for code, description in status_codes.items():
    print(f"{code}: {description}")
