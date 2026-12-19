from fastapi import APIRouter, Depends, Path, status

from app.core.security import csrf_check, get_user_from_token
from app.models.user_models import User
from app.schemas.request_schemas import NewRequestData, RequestsResponse, RequestReponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_session
from app.services.request_services import RequestService
from app.services.rooms_service import RoomService
from app.exceptions import NoSuchRequestException, NoSuchRoomException

request_router = APIRouter(prefix="/requests")

async def get_request_service(session: AsyncSession = Depends(get_session)):

    return RequestService(session=session)

async def get_room_service(session: AsyncSession = Depends(get_session)):

    return RoomService(session=session)

@request_router.post(
    path="/",
    status_code=201,
    dependencies=[Depends(csrf_check)]
)
async def add_new_request(
    new_request: NewRequestData,
    request_service: RequestService = Depends(get_request_service),
    room_service: RoomService = Depends(get_room_service),
    current_user: User = Depends(get_user_from_token)
):

    room = await room_service.get_room_by_name(name=new_request.room)

    if room is None:

        raise NoSuchRoomException(status_code=status.HTTP_404_NOT_FOUND)

    await request_service.add_new_request(
        new_request=new_request,
        user_id=current_user.id,
        room_id=room.id
    )

@request_router.get(
    path="/",
    status_code=200,
    response_model=RequestsResponse
)
async def get_my_requests(
    status_filter: str = "all",
    request_service: RequestService = Depends(get_request_service),
    current_user: User = Depends(get_user_from_token)
):

    requests = await request_service.get_user_requests(user_id=current_user.id, status_filter=status_filter)

    return RequestsResponse(requests=requests)

@request_router.get(
    path="/{request_id}",
    status_code=200,
    response_model=RequestReponse
)
async def get_my_request_by_id(
    request_id: int = Path(..., gt=0),
    request_service: RequestService = Depends(get_request_service),
    current_user: User = Depends(get_user_from_token)
):

    request = await request_service.get_user_request_by_id(user_id=current_user.id, request_id=request_id)

    if request is None:
        raise NoSuchRequestException(status_code=status.HTTP_404_NOT_FOUND)

    return request