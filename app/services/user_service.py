from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user_schemas import UserRegisterRequest
from app.repositories.user_repo import UserRepo
from app.exceptions import (
    UserAlreadyExistsException
)
from fastapi import status
from app.core.security import get_password_hash
from app.models.user_models import User
from sqlalchemy.exc import IntegrityError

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

        except IntegrityError as exc:

            await self.session.rollback()

            if getattr(exc.orig, "pgcode", None) == "23505":

                raise UserAlreadyExistsException(
                    status_code=status.HTTP_409_CONFLICT
                )

            raise


        await self.session.commit()

    async def get_user_by_login(
        self,
        login: str
    ):

        return await self.repo.get_user_by_login(user_login=login)