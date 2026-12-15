from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime, timezone

from app.schemas.reviews_schemas import ReviewResponse
from app.models.requests_models import PaymentType, RequestStatus

from typing import Any

class NewRequestData(BaseModel):

    room: str = Field(..., max_length=50)
    start_date: datetime = Field(...)
    payment: PaymentType = Field(...)

    @field_validator("start_date")
    @classmethod
    def check_start_date(cls, start_date: datetime) -> datetime:

        if start_date < datetime.now(timezone.utc):

            raise ValueError("Дата начала не может быть в прошлом")
        
        return start_date.astimezone(timezone.utc).replace(tzinfo=None)

class RequestReponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    room: str = Field(..., max_length=50)
    payment: PaymentType = Field(...)
    status: RequestStatus = Field(...)
    start_time: datetime
    reviews: list[ReviewResponse]

    @field_validator("room", mode="before")
    @classmethod
    def extract_room_name(cls, v: Any):

        if isinstance(v, str):
            return v
        elif (hasattr(v, "name")):
            return v.name
        ValueError("Некорректное значение комнаты")

class RequestsResponse(BaseModel):

    requests: list[RequestReponse]