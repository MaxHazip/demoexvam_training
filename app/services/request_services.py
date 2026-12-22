from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.request_schemas import NewRequestData, AdminChangeRequestStatusRequest
from app.models.requests_models import Request, RequestStatus
from app.repositories.request_repo import RequestRepo
from app.exceptions import NoSuchRequestException, NoSuchRequestStatusException
from fastapi import status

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
        user_id: int,
        status_filter: str
    ):

        if status_filter != "all" and status_filter not in [item.value for item in RequestStatus]:
            raise NoSuchRequestStatusException(status_code=status.HTTP_404_NOT_FOUND)

        requests = await self.repo.get_requests_by_user_id_with_filter(user_id=user_id, status_filter=status_filter)

        return requests

    async def get_user_request_by_id(
        self,
        user_id: int,
        request_id: int
    ):

        return await self.repo.get_user_request_by_id(user_id=user_id, request_id=request_id)

    async def admin_get_requests(
        self,
        status_filter: str
    ):

        if status_filter != "all" and status_filter not in [item.value for item in RequestStatus]:
            raise NoSuchRequestStatusException(status_code=status.HTTP_404_NOT_FOUND)

        return await self.repo.admin_get_requests(status_filter=status_filter)

    async def change_request_status(
        self,
        request_id: int,
        request_status: AdminChangeRequestStatusRequest
    ):

        request = await self.repo.get_request_by_id(request_id=request_id)

        if not request:

            raise NoSuchRequestException(status_code=status.HTTP_400_BAD_REQUEST)

        await self.repo.change_request_status(request=request, new_status=request_status.status)

        await self.session.commit()