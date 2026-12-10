from fastapi import APIRouter, Depends

from dependencies.common import common_parameters
from dependencies.authentication import verify_token

router = APIRouter(
    prefix="/users",
    tags=['Users']
)


@router.get("/")
def get_users(
    params: dict = Depends(common_parameters)
):
    return {
        "message": "User list",
        "skip": params["skip"],
        "limit": params["limit"]
    }


@router.get("/profile")
def get_profile(
    current_user: dict = Depends(verify_token)
):
    return {
        "message": "User profile",
        "user": current_user
    }