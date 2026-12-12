from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.user import UserCreate
from app.services.user import UserService, get_user_service

router = APIRouter()


@router.get("/users")
async def read_users(service: UserService = Depends(get_user_service)):
    result = await service.read_users()

    return result


@router.get("/users/me")
async def read_current_user(
    current_user: User = Depends(get_current_user),
):
    return current_user


@router.get("/users/{id}")
async def read_user(id: int, service: UserService = Depends(get_user_service)):
    result = await service.read_user(id)
    return result


@router.post("/users")
async def create_user(
    user_in: UserCreate, service: UserService = Depends(get_user_service)
):
    await service.create_user(user_in)
    return "Succesfully created a user."
