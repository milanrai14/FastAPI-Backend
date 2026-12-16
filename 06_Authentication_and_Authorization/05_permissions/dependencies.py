from fastapi import Depends, HTTPException, status

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from models import User
from permissions import Permission

security = HTTPBearer()


# Demo users with assigned permissions
demo_users = {

    "admin-demo-token": User(
        id=1,
        username="admin",
        email="admin@example.com",
        permissions=set(Permission)
    ),

    "manager-demo-token": User(
        id=2,
        username="manager",
        email="manager@example.com",
        permissions={
            Permission.PRODUCT_READ,
            Permission.PRODUCT_CREATE,
            Permission.PRODUCT_UPDATE
        }
    ),

    "employee-demo-token": User(
        id=3,
        username="employee",
        email="employee@example.com",
        permissions={
            Permission.PRODUCT_READ
        }
    ),

    "customer-demo-token": User(
        id=4,
        username="customer",
        email="customer@example.com",
        permissions={
            Permission.PRODUCT_READ
        }
    )
}


# Identify authenticated user
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials

    user = demo_users.get(token)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )

    return user


# Check required permission
def require_permission(
    required_permission: Permission
):

    def permission_checker(
        current_user: User = Depends(get_current_user)
    ):

        if required_permission not in current_user.permissions:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have the required permission"
            )

        return current_user

    return permission_checker