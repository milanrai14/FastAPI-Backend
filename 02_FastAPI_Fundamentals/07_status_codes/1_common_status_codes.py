"""
Common HTTP Status codes are standarize3d numerical responses that descirbe the
outcome of an HTTP request. They are grouped into five categories based on their purpose.
Categories of HTTP Status Codes
Category	Range	Description
Informational	100–199	Request received; processing continues.
Successful	200–299	Request completed successfully.
Redirection	300–399	Further action is required to complete the request.
Client Error	400–499	Problem with the client's request.
Server Error	500–599	Server failed to process a valid request.
"""
# Successful Status Codes
OK = 200
CREATED = 201
ACCEPTED = 202
NO_CONTENT = 204

# Client Error Status Codes
BAD_REQUEST = 400
UNAUTHORIZED = 401
FORBIDDEN = 403
NOT_FOUND = 404
METHOD_NOT_ALLOWED = 405
UNPROCESSABLE_CONTENT = 422

# Server Error Status Codes
INTERNAL_SERVER_ERROR = 500
BAD_GATEWAY = 502
SERVICE_UNAVAILABLE = 503
GATEWAY_TIMEOUT = 504


print("Success:", OK)
print("Created:", CREATED)
print("Not Found:", NOT_FOUND)
print("Server Error:", INTERNAL_SERVER_ERROR)