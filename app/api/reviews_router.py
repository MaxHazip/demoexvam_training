from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import csrf_check, get_user_from_token
from app.core.database import get_session
from app.services.review_service import ReviewService
from app.models.user_models import User
from app.schemas.reviews_schemas import ReviewRequest

review_router = APIRouter(prefix="/reviews")

async def get_review_service(session: AsyncSession = Depends(get_session)):

    return ReviewService(session=session)

@review_router.post(
    path="/",
    status_code=201,
    dependencies=[Depends(csrf_check)]
)
async def create_new_review(
    new_review: ReviewRequest,
    current_user: User = Depends(get_user_from_token),
    review_service: ReviewService = Depends(get_review_service)
):

    await review_service.create_new_review(request_id=new_review.request_id, user_id=current_user.id, new_review=new_review)