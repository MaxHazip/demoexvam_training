from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.rooms_schemas import AvailableRoomsResponse
from app.core.security import get_user_from_token
from app.services.rooms_service import RoomService
from app.core.database import get_session

rooms_router = APIRouter(prefix="/rooms")

async def get_room_service(session: AsyncSession = Depends(get_session)):

    return RoomService(session=session)

@rooms_router.get(
    path="/",
    status_code=200,
    response_model=AvailableRoomsResponse,
    dependencies=[Depends(get_user_from_token)]
)
async def get_available_rooms(
    room_service: RoomService = Depends(get_room_service)
):

    rooms = await room_service.get_rooms()

    return AvailableRoomsResponse(rooms=rooms)