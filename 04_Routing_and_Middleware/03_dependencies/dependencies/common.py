"""
This file contains reusable dependency functions.
"""
from fastapi import Query

def common_parameters(
        skip: int = 10,
        limit: int = Query(default=10, le=100)
    ):
    return {
        "skip": skip, 
        "limit": limit
    }

"""
- common_parameters() is a reusable dependency function.
- skip specifies how many records to skip.
- limit specifies the maximum number of records to retrieve.
- Query(le=100) ensures the limit does not exceed 100.
"""