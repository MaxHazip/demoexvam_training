from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError

from app.exceptions import (
    UserAlreadyExistsException,
    RoomTypeAlreayExistsException,
    RoomAlreayExistsException,
    NoSuchRoomTypeException,
    InvalidTokenCredentialsException,
    NoSuchUserException,
    InvalidAuthCredentialsException,
    ForbiddenException,
    WrongIdTypeException,
    NoRequiredFieldsInTokenException,
    NoSuchHeaderException,
    InvalidCSRFTokenException,
    WrongCSRFTypeException,
    UntrustedOriginException,
    NoSuchRequestException,
    NoSuchRoomException,
    NoSuchRequestStatusException,
    EventNotEndException
)
from app.handlers import (
    user_already_exists_handler,
    room_type_alreay_exists_handler,
    room_already_exists_hanler,
    no_such_room_type_handler,
    invalid_token_credentials_handler,
    no_such_user_handler,
    invalid_auth_credentials_handler,
    forbidden_handler,
    wrong_id_type_handler,
    no_required_in_token_handler,
    no_such_header,
    invalid_csrf_token_exception,
    wrong_csrf_type_exception,
    untrusted_origin_handler,
    no_such_request_handler,
    no_such_room_handler,
    no_such_request_status_handler,
    event_not_end_handler,
    request_validation_handler
)

from app.api.users_router import users_router
from app.api.rooms_router import rooms_router
from app.api.request_router import request_router
from app.api.admin_router import admin_router
from app.api.reviews_router import review_router
from app.api.pages_router import templates_router

app = FastAPI(title="Конференции.РФ")

app.add_exception_handler(UserAlreadyExistsException, user_already_exists_handler)
app.add_exception_handler(RoomTypeAlreayExistsException, room_type_alreay_exists_handler)
app.add_exception_handler(RoomAlreayExistsException, room_already_exists_hanler)
app.add_exception_handler(NoSuchRoomTypeException, no_such_room_type_handler)
app.add_exception_handler(InvalidTokenCredentialsException, invalid_token_credentials_handler)
app.add_exception_handler(NoSuchUserException, no_such_user_handler)
app.add_exception_handler(InvalidAuthCredentialsException, invalid_auth_credentials_handler)
app.add_exception_handler(ForbiddenException, forbidden_handler)
app.add_exception_handler(NoRequiredFieldsInTokenException, no_required_in_token_handler)
app.add_exception_handler(WrongIdTypeException, wrong_id_type_handler)
app.add_exception_handler(NoSuchHeaderException, no_such_header)
app.add_exception_handler(InvalidCSRFTokenException, invalid_csrf_token_exception)
app.add_exception_handler(WrongCSRFTypeException, wrong_csrf_type_exception)
app.add_exception_handler(UntrustedOriginException, untrusted_origin_handler)
app.include_router(users_router)

app.include_router(rooms_router)

app.add_exception_handler(NoSuchRequestException, no_such_request_handler)
app.add_exception_handler(NoSuchRoomException, no_such_room_handler)
app.include_router(request_router)

app.include_router(admin_router)

app.add_exception_handler(NoSuchRequestStatusException, no_such_request_status_handler)
app.add_exception_handler(EventNotEndException, event_not_end_handler)
app.include_router(review_router)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

app.add_exception_handler(RequestValidationError, request_validation_handler)
app.include_router(templates_router)