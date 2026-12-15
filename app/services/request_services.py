from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.request_schemas import NewRequestData
from app.models.requests_models import Request
from app.repositories.request_repo import RequestRepo

class RequestService():

    def __init__(
        self,
        session: AsyncSession
    ):
        self.session = session
        self.repo = RequestRepo(session=self.session)

    async def add_new_request(
        self,
        new_request: NewRequestData,
        user_id: int,
        room_id: int
    ):

        new_request_orm = Request(
            room_id=room_id,
            payment=new_request.payment,
            user_id=user_id,
            start_time=new_request.start_date,
        )

        await self.repo.add_new_request(new_request=new_request_orm)

        await self.session.commit()

    async def get_user_requests(
        self,
        user_id: int
    ):

        requests = await self.repo.get_requests_by_user_id(user_id=user_id)

        return requests

    async def get_user_request_by_id(
        self,
        user_id: int,
        request_id: int
    ):

        return await self.repo.get_user_request_by_id(user_id=user_id, request_id=request_id)