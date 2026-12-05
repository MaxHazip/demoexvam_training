from fastapi import APIRouter, Depends, Cookie

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.services.user_service import UserService
from app.models.user_models import User
from app.core.security import get_user_from_token, require_admin
from fastapi import Response
from app.schemas.user_schemas import (

    UserRegisterRequest,
    UserAuthRequest

)
from app.core.settings import settings

users_router = APIRouter(prefix="/users")

def get_users_service(
    session: AsyncSession = Depends(get_session)
):
    return UserService(session=session)

@users_router.post(
    path="/register",
    status_code=201
)
async def register(
    new_user: UserRegisterRequest,
    service: UserService = Depends(get_users_service)
):

    await service.create_new_user(user=new_user)

@users_router.post(
    path="/auth",
    status_code=200,
)
async def auth(
    response: Response,
    user_data: UserAuthRequest,
    user_service: UserService = Depends(get_users_service)
):

    token = await user_service.user_auth(
        user_data=user_data
    )

    response.set_cookie(
        key="access-token",
        value=token,
        httponly=True,
        max_age=settings.COOKIE_AGE,
        secure=settings.SECURE,
        samesite="lax"
    )

@users_router.post(
    path="/logout",
    status_code=200
)
async def logout(
    response: Response
):

    response.delete_cookie(key="access-token")

@users_router.get(
    path="/health",
    status_code=200
)
async def health_check(
    token: str | None = Cookie(default=None),
):

    user = get_user_from_token(token=token)

    return {
        "message": "ok"
    }

@users_router.get(
    path="/health/admin",
    status_code=200
)
async def only_admin_health_check(
    verefied_user: User = Depends(require_admin)
):

    return {
        "message": "ok"
    }