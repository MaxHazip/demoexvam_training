from pydantic import BaseModel, Field, ConfigDict
    
class RoomCreateRequest(BaseModel):

    name: str = Field(..., min_length=3, pattern=r"^[А-Яа-яЁёA-Za-z0-9№]{3,}([ -][А-Яа-яЁёA-Za-z0-9№]+)*$", max_length=50)
    room_type: str = Field(..., min_length=3, max_length=50)

    model_config = ConfigDict(str_strip_whitespace=True)