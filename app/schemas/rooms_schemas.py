from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Any
    
class RoomCreateRequest(BaseModel):

    name: str = Field(..., min_length=3, pattern=r"^[А-Яа-яЁёA-Za-z0-9№]{3,}([ -][А-Яа-яЁёA-Za-z0-9№]+)*$", max_length=50)
    room_type: str = Field(..., min_length=3, max_length=50)

    model_config = ConfigDict(str_strip_whitespace=True)

class AvailableRoomResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    name: str = Field(..., max_length=50)
    room_type: str = Field(..., max_length=50)

    @field_validator("room_type", mode="before")
    @classmethod
    def exctract_room_type_name(cls, v: Any) -> str:
    
        if hasattr(v, "name"):
            return v.name
        return v

    

class AvailableRoomsResponse(BaseModel):

    rooms: list[AvailableRoomResponse]