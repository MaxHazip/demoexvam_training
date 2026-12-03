from pwdlib import PasswordHash

from datetime import timedelta, datetime, UTC

from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, status

import jwt


from app.core.settings import settings
from app.repositories.user_repo import UserRepo
from app.core.database import get_session
from app.exceptions import (
    InvalidTokenCredentialsException, 
    NoSuchUserException,
    ForbiddenException
)
from app.models.user_models import User, UserRoles

from sqlalchemy.ext.asyncio import AsyncSession

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/auth")

async def get_user_repo(session: AsyncSession = Depends(get_session)):
    return UserRepo(session=session)



PASSWORDHASH = PasswordHash.recommended()

def get_password_hash(
    plain_password: str
):

    return PASSWORDHASH.hash(plain_password)

def verify_password(
    plain_password: str,
    hashed_password: str
):

    return PASSWORDHASH.verify(plain_password, hashed_password)

def create_token(
    user_data: dict
):

    to_encode = user_data.copy()

    expire = datetime.now(UTC) + timedelta(minutes=120)

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, settings.SECRET_KEY, settings.JWT_ALG)

async def get_user_from_token(
    repo: UserRepo = Depends(get_user_repo),
    token: OAuth2PasswordBearer = Depends(oauth2_scheme)
):

    try:

        payload = jwt.decode(jwt=token, key=settings.SECRET_KEY, algorithms=settings.JWT_ALG)

        user_id = payload["sub"]

        if not user_id:
            raise InvalidTokenCredentialsException(
                status_code=status.HTTP_401_UNAUTHORIZED
            )

    except jwt.PyJWTError:
        raise InvalidTokenCredentialsException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    current_user = await repo.get_user_by_id(user_id=int(user_id))

    if not current_user:
        raise NoSuchUserException(
            status_code=status.HTTP_404_NOT_FOUND
        )

    return current_user

async def verify_user(
    current_user: User = Depends(get_user_from_token)
):

    if current_user.role != UserRoles.ADMIN:
        raise ForbiddenException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    return current_user