from enum import Enum

class Permissio(str, Enum):
    #User permission
    USER_CREATE = "user:create"
    USER_READ = "user:read"
    USER_UPDATE = "user:update"

    USER_DELETE = "user:delete"

    # Product permissions
    PRODUCT_CREATE = "product:create"

    PRODUCT_READ = "product:read"

    PRODUCT_UPDATE = "product:update"

    PRODUCT_DELETE = "product:delete"

"""
Why use permission strings?

They provide a consistent naming convention:
resource:action
"""