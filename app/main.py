from fastapi import FastAPI

from app.exceptions import (
    UserAlreadyExistsException,
    RoomTypeAlreayExistsException,
    RoomAlreayExistsException,
    NoSuchRoomTypeException
)
from app.handlers import (
    user_already_exists_handler,
    room_type_alreay_exists_handler,
    room_already_exists_hanler,
    no_such_room_type_handler
)

app = FastAPI(title="Конференции.РФ")

app.add_exception_handler(UserAlreadyExistsException, user_already_exists_handler)
app.add_exception_handler(RoomTypeAlreayExistsException, room_type_alreay_exists_handler)
app.add_exception_handler(RoomAlreayExistsException, room_already_exists_hanler)
app.add_exception_handler(NoSuchRoomTypeException, no_such_room_type_handler)