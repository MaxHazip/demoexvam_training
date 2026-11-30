from pydantic import BaseModel, Field, ConfigDict

class RoomTypesCreateRequest(BaseModel):

    name: str = Field(..., max_length=50, min_length=3)

    model_config = ConfigDict(str_strip_whitespace=True)