from fastapi import Request, status
from fastapi.responses import JSONResponse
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

async def user_already_exists_handler(requset: Request, exc: UserAlreadyExistsException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Пользователь с таким email или телефоном уже существует"
        }
    )

async def room_type_alreay_exists_handler(request: Request, exc: RoomTypeAlreayExistsException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Тип комнаты уже существует"
        }
    )

async def room_already_exists_hanler(request: Request, exc: RoomAlreayExistsException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Помещение с таким назанием уже существует"
        }
    )

async def no_such_room_type_handler(request: Request, exc: NoSuchRoomTypeException):

    return  JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Такого типа комнаты несуществует"
        }
    )

async def invalid_token_credentials_handler(request: Request, exc: InvalidTokenCredentialsException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Ошибка токена"
        }
    )

async def no_such_user_handler(request: Request, exc: NoSuchUserException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Нет такого пользователя"
        }
    )

async def invalid_auth_credentials_handler(request: Request, exc: InvalidAuthCredentialsException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Неправильный логин или пароль"
        }
    )

async def forbidden_handler(request: Request, exc: ForbiddenException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "У вас нет прав на выполнение этой операции"
        }
    )

async def no_required_in_token_handler(request: Request, exc: NoRequiredFieldsInTokenException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Нет обязательных полей в токене"
        }
    )

async def wrong_id_type_handler(request: Request, exc: WrongIdTypeException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Неверный тип id в токене"
        }
    )

async def no_such_header(request: Request, exc: NoSuchHeaderException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Отсутствует заголовок"
        }
    )

async def invalid_csrf_token_exception(request: Request, exc: InvalidCSRFTokenException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Не совпадают csrf токены"
        }
    )

async def wrong_csrf_type_exception(request: Request, exc: WrongCSRFTypeException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Неверный тип данных csrf токена"
        }
    )

async def untrusted_origin_handler(request: Request, exc: UntrustedOriginException):

    return JSONResponse(
        status_code=status.HTTP_403_FORBIDDEN,
        content={
            "message": "Запрос с недоверенного источника"
        }
    )

async def no_such_request_handler(request: Request, exc: NoSuchRequestException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Нет такого запроса"
        }
    )

async def no_such_room_handler(request: Request, exc: NoSuchRoomException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Нет такого помещения"
        }
    )

async def no_such_request_status_handler(request: Request, exc: NoSuchRequestStatusException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Неверный статус заявки"
        }
    )

async def event_not_end_handler(request: Request, exc: EventNotEndException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": "Событие еще не закончилось"
        }
    )

async def request_validation_handler(request: Request, exc: RequestValidationError):

    errors = exc.errors()

    details = []

    for error in errors:

        error_type = error["type"]

        ctx = error.get("ctx", {})

        loc = error.get("loc", [])

        error_field = loc[-1] if loc else None

        msg = error.get("msg", "Некорректное значение")

        if error_type == "missing":
            msg = "Обязательное поле"
        elif error_type == "string_too_short":

            msg = f"Минимум {ctx["min_length"]} символов"

        elif error_type == "string_too_long":
            msg = f"Максимум {ctx["max_length"]} символов"

        elif error_type == "string_pattern_mismatch":

            if error_field == "login":
                msg = "Используйте латинские буквы и цифры"
            if error_field == "full_name":
                msg = "Используйте кириллицу и пробелы"
            if error_field == "email":
                msg = "Неверный формат почты"
            if error_field == "phone":
                msg = "Используйте формат 8(XXX)XXX-XX-XX"

        elif error_type == "string_type":

            msg = "Введите текст"

        elif error_type == "value_error":
        
            msg = str(ctx.get("error") or "Непредвиденная ошибка")



        details.append(
            {
                "type": error_type,
                "loc": loc,
                "msg": msg,
            }
        )

    return JSONResponse(
        status_code=422,
        content={
            "detail": details
        }
    )