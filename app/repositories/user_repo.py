from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user_models import User
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from app.exceptions import UserAlreadyExistsException

class UserRepo:

    def __init__(self, session: AsyncSession):

        self.session = session

    async def add_new_user(
        self,
        user: User
    ):

        try:

            self.session.add(user)
            await self.session.flush()

        except IntegrityError as exc:

            await self.session.rollback()

            if getattr(exc.orig, "pgcode", None) == "23505":

                raise UserAlreadyExistsException()

            raise
            

    async def get_user_by_email(
        self,
        user_email: str
    ):

        stmt = select(User).where(User.email == user_email)

        return await self.session.scalar(stmt)

    async def get_user_by_login(
        self,
        user_login: str
    ):

        stmt = select(User).where(User.login == user_login)

        return await self.session.scalar(stmt)

    async def get_user_by_phone(
            self,
            user_phone: str
        ):
    
            stmt = select(User).where(User.phone == user_phone)
    
            return await self.session.scalar(stmt)