from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user_schemas import UserRegisterRequest, UserAuthRequest
from app.repositories.user_repo import UserRepo
from app.exceptions import (
    UserAlreadyExistsException,
    NoSuchUserException,
    InvalidAuthCredentialsException
)
from fastapi import status
from app.core.security import get_password_hash, verify_password, create_token
from app.models.user_models import User
from sqlalchemy.exc import IntegrityError
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import status

class UserService:

    def __init__(self, session: AsyncSession):
        self.session = session
        self.repo = UserRepo(session=session)

    async def create_new_user(
        self,
        user: UserRegisterRequest
    ):
        if await self.repo.get_user_by_email(user_email=user.email):
            raise UserAlreadyExistsException(status_code=status.HTTP_409_CONFLICT)

        if await self.repo.get_user_by_phone(user_phone=user.phone):
            raise UserAlreadyExistsException(status_code=status.HTTP_409_CONFLICT)
        
        if await self.repo.get_user_by_login(user_login=user.login):
            raise UserAlreadyExistsException(status_code=status.HTTP_409_CONFLICT)

        password_hash = get_password_hash(user.password)

        new_user = User(
            login=user.login,
            hashed_password=password_hash,
            full_name=user.full_name,
            phone=user.phone,
            email=user.email.lower()
        )

        try:

            await self.repo.add_new_user(user=new_user)

            await self.session.commit()

        except IntegrityError as exc:

            await self.session.rollback()

            if getattr(exc.orig, "pgcode", None) == "23505":

                raise UserAlreadyExistsException(
                    status_code=status.HTTP_409_CONFLICT
                )

            raise

    async def user_auth(
        self,
        user_data: UserAuthRequest
    ):

        user = await self.repo.get_user_by_login(user_login=user_data.login)

        password_hash = "$argon2id$v=19$m=65536,t=3,p=4$6LRSaJHrVNYkf+cNmBb/xg$dac8fGFaL5NIzeq7Y31HiA0AiXUMlBYaEBKzndIbnvI"

        if user:
            password_hash = user.hashed_password

        is_password_correct = verify_password(user_data.password, password_hash)

        if not user or not is_password_correct:
            raise InvalidAuthCredentialsException(
                status_code=status.HTTP_401_UNAUTHORIZED
            )

        data_to_token = {
            "sub": str(user.id)
        }

        return create_token(data_to_token)

