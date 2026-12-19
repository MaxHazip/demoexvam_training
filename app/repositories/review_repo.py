from sqlalchemy.ext.asyncio import AsyncSession

from app.models.reviews_models import Review

class ReviewRepo():

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_new_review(
        self,
        new_review: Review
    ):

        self.session.add(new_review)

        await self.session.flush()