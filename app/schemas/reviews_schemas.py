from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import Any

class ReviewResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    content: str = Field(...)
    created_at: datetime = Field(...)
    user: str = Field(...)

    @field_validator("user", mode="before")
    @classmethod
    def extract_user_name(cls, v: Any) -> str:
        if isinstance(v, str):
            return v
        if hasattr(v, "name"):
            return v.name
        raise ValueError("Не удалось получить пользователя")
