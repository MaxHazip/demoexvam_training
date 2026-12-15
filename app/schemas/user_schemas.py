from pydantic import BaseModel, Field, EmailStr

class UserRegisterRequest(BaseModel):

    login: str = Field(..., min_length=6, max_length=50, pattern=r"^[A-Za-z0-9]{6,50}$")
    password: str = Field(..., min_length=8, max_length=50)
    full_name: str = Field(..., min_length=3, pattern=r"^[А-Яа-яЁё]+([ ][А-Яа-яЁё]+)*$", max_length=255, examples=["Иван Иванов"])
    email: EmailStr = Field(..., max_length=255, pattern=r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
    phone: str = Field(..., pattern=r"^8\([0-9]{3}\)[0-9]{3}-[0-9]{2}-[0-9]{2}$", max_length=15)

class UserAuthRequest(BaseModel):

    login: str = Field(..., min_length=6, max_length=50, pattern=r"^[A-Za-z0-9]{6,50}$")
    password: str = Field(..., min_length=6, max_length=50)

class UserResponse(BaseModel):
    login: str = Field(..., min_length=6, max_length=50, pattern=r"^[A-Za-z0-9]{6,50}$")