from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.services.auth import AuthService, get_auth_service

router = APIRouter()


@router.post("/login")
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    service: AuthService = Depends(get_auth_service),
):
    access_token = await service.authenticate_user(
        email=form_data.username, password=form_data.password
    )

    return {"access_token": access_token, "token-type": "bearer"}
