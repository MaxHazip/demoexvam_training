from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.requests_models import Request, RequestStatus

class RequestRepo():

    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_new_request(
        self,
        new_request: Request
    ):

        self.session.add(new_request)
        await self.session.flush()

    async def get_requests_by_user_id_with_filter(
        self,
        user_id: int,
        status_filter: str 
    ):

        stmt = select(Request).where(Request.user_id == user_id)

        if status_filter != "all":
            stmt = stmt.where(Request.status == status_filter)

        result = await self.session.scalars(stmt)

        return result.all()

    async def get_user_request_by_id(
        self,
        user_id: int,
        request_id: int
    ):

        stmt = select(Request).where(Request.id == request_id, Request.user_id == user_id)

        return await self.session.scalar(stmt)

    async def get_request_by_id(
        self,
        request_id: int
    ):

        return await self.session.get(Request, request_id)

    async def admin_get_requests(
        self,
        status_filter: str
    ):

        stmt = select(Request)
        
        if status_filter != "all":
            stmt = stmt.where(Request.status == status_filter)
        
        result = await self.session.scalars(stmt)
        
        return result.all()

    async def change_request_status(
        self,
        request: Request,
        new_status: RequestStatus
    ):

        request.status = new_status
        await self.session.flush()