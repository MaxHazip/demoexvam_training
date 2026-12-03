from fastapi import FastAPI

from app.exceptions import (
    UserAlreadyExistsException,
    RoomTypeAlreayExistsException,
    RoomAlreayExistsException,
    NoSuchRoomTypeException,
    InvalidTokenCredentialsException,
    NoSuchUserException,
    InvalidAuthCredentialsException,
    ForbiddenException
)
from app.handlers import (
    user_already_exists_handler,
    room_type_alreay_exists_handler,
    room_already_exists_hanler,
    no_such_room_type_handler,
    invalid_token_credentials_handler,
    no_such_user_handler,
    invalid_auth_credentials_handler,
    forbidden_handler
)

from app.api.users_router import users_router

app = FastAPI(title="Конференции.РФ")

app.add_exception_handler(UserAlreadyExistsException, user_already_exists_handler)
app.add_exception_handler(RoomTypeAlreayExistsException, room_type_alreay_exists_handler)
app.add_exception_handler(RoomAlreayExistsException, room_already_exists_hanler)
app.add_exception_handler(NoSuchRoomTypeException, no_such_room_type_handler)
app.add_exception_handler(InvalidTokenCredentialsException, invalid_token_credentials_handler)
app.add_exception_handler(NoSuchUserException, no_such_user_handler)
app.add_exception_handler(InvalidAuthCredentialsException, invalid_auth_credentials_handler)
app.add_exception_handler(ForbiddenException, forbidden_handler)
app.include_router(users_router)