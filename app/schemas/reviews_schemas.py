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
        
        if hasattr(v, "login"):
            return v.login
        return v

class ReviewRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    content: str = Field(..., min_length=1)
    request_id: int = Field(..., gt=0)
     