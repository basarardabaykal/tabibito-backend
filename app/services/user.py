from datetime import datetime

from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.results import SuccessResult
from app.core.security import hash_password
from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate


class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def read_users(self):
        result = await self.db.scalars(select(User))
        return SuccessResult[list[User]](
            detail="Successfully retrieved all users.",
            data=list(result.all()),
        )

    async def read_user(self, id: int):
        user = await self.db.get(User, id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No user with the given id found.",
            )

        return (
            SuccessResult[User](
                detail="Successfully retrieved the user.",
                data=user,
            ),
        )

    async def create_user(self, user_in: UserCreate):
        new_user = User(
            email=user_in.email,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            hashed_password=hash_password(user_in.password),
        )
        self.db.add(new_user)
        await self.db.commit()
        await self.db.refresh(new_user)

        return SuccessResult[User](
            detail="Successfully created the user.", data=new_user
        )


def get_user_service(db: AsyncSession = Depends(get_db)):
    return UserService(db)
