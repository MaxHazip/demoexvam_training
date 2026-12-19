from pydantic import BaseModel, Field, field_validator, ConfigDict, model_validator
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

        if start_date.utcoffset() is not None:

            start_date = start_date.astimezone().replace(tzinfo=None)

        if start_date < datetime.now():

            raise ValueError("Дата начала не может быть в прошлом")
        
        return start_date

class RequestReponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(...)
    room: str = Field(..., max_length=50)
    payment: PaymentType = Field(...)
    status: RequestStatus = Field(...)
    start_time: datetime
    reviews: list[ReviewResponse]

    @field_validator("room", mode="before")
    @classmethod
    def extract_room_name(cls, v: Any):

        if (hasattr(v, "name")):
            return v.name
        return v

class RequestsResponse(BaseModel):

    requests: list[RequestReponse]

class AdminRequestResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(...)
    full_name: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=15)
    email: str = Field(..., max_length=255)
    room: str = Field(..., max_length=50)
    start_time: datetime = Field(...)
    payment: PaymentType = Field(...)
    status: RequestStatus = Field(...)

    @model_validator(mode="before")
    @classmethod
    def exctract_fields(cls, data: Any) -> Any:

        if not isinstance(data, dict):

            user = getattr(data, "user", None)
            room = getattr(data, "room", None)

            return {
                "id": data.id,
                "full_name": user.full_name if user else None,
                "phone": user.phone if user else None,
                "email": user.email if user else None,
                "room": room.name if room else None,
                "start_time": data.start_time,
                "payment": data.payment,
                "status": data.status
            }

        return data

class AdminRequestsResponse(BaseModel):

    requests: list[AdminRequestResponse]

class AdminChangeRequestStatusRequest(BaseModel):

    status: RequestStatus