from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.services.request_services import RequestService
from app.schemas.request_schemas import AdminRequestsResponse, AdminChangeRequestStatusRequest
from app.core.security import require_admin, csrf_check

async def get_request_servise(session: AsyncSession = Depends(get_session)):

    return RequestService(session=session)

admin_router = APIRouter(prefix="/admin")

@admin_router.get(
    path="/requests",
    response_model=AdminRequestsResponse,
    status_code=200,
    dependencies=[Depends(require_admin)]
)
async def admin_get_requests(
    status_filter: str = "all",
    requests_servise: RequestService = Depends(get_request_servise)
):

    requests = await requests_servise.admin_get_requests(status_filter=status_filter)

    return AdminRequestsResponse(requests=requests)

@admin_router.patch(
    path="/requests/{request_id}/status",
    status_code=200,
    dependencies=[Depends(require_admin), Depends(csrf_check)]
)
async def change_request_status(
    new_status: AdminChangeRequestStatusRequest,
    request_id: int = Path(..., gt=0),
    requests_service: RequestService = Depends(get_request_servise)
):

    await requests_service.change_request_status(request_id=request_id, request_status=new_status)

