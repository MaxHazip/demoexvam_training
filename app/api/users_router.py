from fastapi import APIRouter, Depends, Header

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.services.user_service import UserService
from app.models.user_models import User
from app.core.security import get_user_from_token, require_admin, csrf_check, check_origin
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
    status_code=201,
    dependencies=[Depends(check_origin)]
)
async def register(
    new_user: UserRegisterRequest,
    service: UserService = Depends(get_users_service)
):

    await service.create_new_user(user=new_user)

@users_router.post(
    path="/auth",
    status_code=200,
    dependencies=[Depends(check_origin)]
)
async def auth(
    response: Response,
    user_data: UserAuthRequest,
    user_service: UserService = Depends(get_users_service)
):

    jwt_token, csrf_token = await user_service.user_auth(
        user_data=user_data
    )

    response.set_cookie(
        path="/",
        key="access_token",
        value=jwt_token,
        httponly=True,
        max_age=settings.COOKIE_AGE,
        secure=settings.SECURE,
        samesite="lax"
    )

    response.set_cookie(
        path="/",
        key="csrf_token",
        value=csrf_token,
        httponly=False,
        max_age=settings.COOKIE_AGE,
        secure=settings.SECURE,
        samesite="lax"
    )

@users_router.post(
    path="/logout",
    status_code=200
)
async def logout(
    response: Response,
    is_csrf_correct: bool = Depends(csrf_check)
):

    response.delete_cookie(
        path="/",
        key="access_token"
    )

    response.delete_cookie(
        path="/",
        key="csrf_token"
    )

@users_router.get(
    path="/health",
    status_code=200
)
async def health_check(
    current_user: User = Depends(get_user_from_token)
):

    return {
        "message": "ok"
    }

@users_router.post(
    path="/health",
    status_code=200
)
async def csrf_health_check(
    current_user: User = Depends(get_user_from_token),
    is_scrf_correct: bool = Depends(csrf_check)
):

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