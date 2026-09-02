from fastapi import APIRouter, Depends, HTTPException
from typing import Optional
from pydantic import EmailStr, BaseModel, ConfigDict
from uuid import UUID
from app.models import UserSchema
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.config.db import get_db

user_router = APIRouter(prefix="/auth", tags=["User"])


class User(BaseModel):
    name: str
    email: EmailStr
    password: str
    is_activate: Optional[bool] = False
    model_config = ConfigDict(from_attributes=True)


class user_register(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    is_activate: Optional[bool] = False


@user_router.post("/register")
async def register(user: User, db: AsyncSession = Depends(get_db)):
    email_info = await db.execute(
        select(UserSchema).where(UserSchema.email == user.email)
    )
    email_model = email_info.scalars().all()

    if email_model:
        raise HTTPException(detail="User Already Exist", status_code=409)

    user_model = UserSchema(**user.model_dump())
    db.add(user_model)
    await db.commit()
    await db.refresh(user_model)

    return user_register(
        id=user_model.id,
        name=user_model.name,
        email=user_model.email,
        is_activate=user_model.is_activate,
    )


@user_router.post("/login")
async def login():
    pass
