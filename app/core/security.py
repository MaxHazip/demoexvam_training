from pwdlib import PasswordHash

from datetime import timedelta, datetime, UTC

from fastapi import Depends, status, Cookie, Header, Request

import jwt


from app.core.settings import settings
from app.repositories.user_repo import UserRepo
from app.core.database import get_session
from app.exceptions import (
    InvalidTokenCredentialsException, 
    NoSuchUserException,
    ForbiddenException,
    NoRequiredFieldsInTokenException,
    WrongIdTypeException,
    NoSuchHeaderException,
    InvalidCSRFTokenException,
    WrongCSRFTypeException,
    UntrustedOriginException
)
from app.models.user_models import User, UserRoles

from sqlalchemy.ext.asyncio import AsyncSession

import secrets

from urllib.parse import urlsplit

async def get_user_repo(session: AsyncSession = Depends(get_session)):
    return UserRepo(session=session)

async def get_access_token_from_cookie(access_token: str | None = Cookie(default=None)):

    return access_token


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

    expire = datetime.now(UTC) + timedelta(minutes=settings.TOKEN_EXPIRE)

    to_encode.update({"exp": expire})

    csrf_token = secrets.token_urlsafe(32)

    to_encode.update({"csrf": csrf_token})

    return jwt.encode(to_encode, settings.SECRET_KEY, settings.JWT_ALG), csrf_token

def jwt_decode(
    access_token: str | None
):

    if access_token is None:
        raise InvalidTokenCredentialsException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    try:

        payload = jwt.decode(
            jwt=access_token, 
            key=settings.SECRET_KEY, 
            algorithms=[settings.JWT_ALG], 
            options={"require": ["exp", "sub", "csrf"]}
        )

    except jwt.MissingRequiredClaimError:
        raise NoRequiredFieldsInTokenException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )
    except jwt.PyJWTError:
        raise InvalidTokenCredentialsException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    return payload

async def get_user_from_token(
    repo: UserRepo = Depends(get_user_repo),
    access_token: str | None = Depends(get_access_token_from_cookie)
):

    payload = jwt_decode(access_token=access_token)

    user_id = payload["sub"]

    if not user_id:
        raise InvalidTokenCredentialsException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )
    
    try:
        
        current_user = await repo.get_user_by_id(user_id=int(user_id))

    except ValueError:
        raise WrongIdTypeException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    if not current_user:
        raise NoSuchUserException(
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    return current_user

async def csrf_check(
    x_csrf_token: str | None = Header(default=None),
    access_token: str | None = Depends(get_access_token_from_cookie)
):

    if not x_csrf_token:
        raise NoSuchHeaderException(status_code=status.HTTP_403_FORBIDDEN)

    payload = jwt_decode(access_token=access_token)

    csrf_token = payload["csrf"]

    if not isinstance(csrf_token, str):
        raise WrongCSRFTypeException(status_code=status.HTTP_403_FORBIDDEN)

    try:

        if not secrets.compare_digest(x_csrf_token, csrf_token):
            raise InvalidCSRFTokenException(status_code=status.HTTP_403_FORBIDDEN)

    except TypeError:

        raise WrongCSRFTypeException(status_code=status.HTTP_403_FORBIDDEN)

    return True

    


async def require_admin(
    current_user: User = Depends(get_user_from_token)
):

    if current_user.role != UserRoles.ADMIN:
        raise ForbiddenException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    return current_user

async def check_origin(
    request: Request
):
    
    origin = request.headers.get("origin")
    referer = request.headers.get("referer")
    is_referer = False

    trusted = urlsplit(
        settings.TRUSTED_ORIGIN
    )

    if (origin is not None):

        raw_url = origin

    elif (referer is not None):

        raw_url = referer
        is_referer = True

    else:
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )
    

    if raw_url.lower() == "null":
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    try:
        url = urlsplit(
            raw_url
        )

    except ValueError:

        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    if url.scheme not in ["http", "https"]:
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    if not url.hostname:
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    if url.password is not None or url.username is not None:
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    if url.fragment:
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    

    if not is_referer and (url.path or url.query):
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    try:

        if url.port != 0:
            url_port = url.port or (80 if url.scheme == "http" else 443)
        else:
            url_port = 0

        if trusted.port != 0:
            trusted_port = trusted.port or (80 if trusted.scheme == "http" else 443)
        else: 
            trusted_port = 0

    except ValueError:

        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )

    if (
        url.scheme != trusted.scheme
        or url.hostname != trusted.hostname 
        or url_port != trusted_port
    ):
        raise UntrustedOriginException(
            status_code=status.HTTP_403_FORBIDDEN
        )