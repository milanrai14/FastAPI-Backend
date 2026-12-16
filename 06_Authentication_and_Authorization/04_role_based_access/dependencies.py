#Identify the current user and verify their role
from fastapi import Depends, HTTPException, status

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from models import User
from roles import UserRole

security = HTTPBearer()

#Demo authenticated users
demo_users = {
    "admin-demo-token": User(
        id=1,
        username="admin", 
        email="admin@gmail.com",
        role = UserRole.ADMIN
    ),
    "manager-demo-token": User(
        id=2,
        username="manager",
        email="manager@example.com",
        role=UserRole.MANAGER
    ),

    "employee-demo-token": User(
        id=3,
        username="employee",
        email="employee@example.com",
        role=UserRole.EMPLOYEE
    ),

    "customer-demo-token": User(
        id=4,
        username="customer",
        email="customer@example.com",
        role=UserRole.CUSTOMER
    )   
}

#Identify current user
def get_current_user(credentials: HTTPAuthorizationCredentials =Depends(security)):
    token = credentials.credentials
    user = demo_users.get(token)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )

    return user 

#Checks user's role 
def require_role(required_roles: list[UserRole]):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in required_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to access this resource"
            )
        return current_user
    return role_checker