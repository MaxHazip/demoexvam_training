from sqlalchemy.ext.asyncio import AsyncSession

from fastapi import status

from app.repositories.review_repo import ReviewRepo
from app.schemas.reviews_schemas import ReviewRequest
from app.models.reviews_models import Review
from app.services.request_services import RequestService
from app.exceptions import NoSuchRequestException, EventNotEndException
from app.models.requests_models import Request, RequestStatus

class ReviewService():

    def __init__(self, session: AsyncSession):

        self.session = session
        self.repo = ReviewRepo(self.session)
        self.request_service = RequestService(self.session)

    async def create_new_review(
        self,
        request_id: int,
        user_id: int,
        new_review: ReviewRequest
    ):

        request: Request = await self.request_service.get_user_request_by_id(user_id=user_id, request_id=request_id)

        if not request:
            raise NoSuchRequestException(status_code=status.HTTP_404_NOT_FOUND)

        if request.status != RequestStatus.END:
            raise EventNotEndException(status_code=status.HTTP_403_FORBIDDEN)


        new_review_orm = Review(
            content=new_review.content,
            request_id=request_id,
            user_id=user_id
        )

        await self.repo.create_new_review(new_review=new_review_orm)

        await self.session.commit()