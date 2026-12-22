from fastapi.exceptions import HTTPException

class AppException(HTTPException):
    pass

class UserAlreadyExistsException(AppException):
    """Пользователь уже существует"""
    pass

class RoomTypeAlreayExistsException(AppException):
    """Тип комнаты уже существует"""
    pass

class RoomAlreayExistsException(AppException):
    """Помещение с таким названием уже существует"""
    pass

class NoSuchRoomTypeException(AppException):
    """Нет такого типа помещения"""
    pass

class InvalidTokenCredentialsException(AppException):
    """Ошибка токена"""
    pass

class NoSuchUserException(AppException):
    """Нет такого пользователя"""
    pass

class InvalidAuthCredentialsException(AppException):
    """Неправильный логин или пароль"""
    pass

class ForbiddenException(AppException):
    """У вас нет прав на выполнение этой операции"""
    pass

class NoRequiredFieldsInTokenException(AppException):
    """В токене нет обязательных полей"""
    pass

class WrongIdTypeException(AppException):
    """Id пользователя в токене не числовая строка"""
    pass

class NoSuchHeaderException(AppException):
    """Нет такого заголовка"""
    pass

class InvalidCSRFTokenException(AppException):
    """CSRF токены не совпадают"""
    pass

class WrongCSRFTypeException(AppException):
    """Неверный тип csrf токена"""
    pass

class UntrustedOriginException(AppException):
    """Недоверенный источник"""
    pass

class NoSuchRequestException(AppException):
    """Нет такого запроса"""
    pass

class NoSuchRoomException(AppException):
    """Нет такой комнаты"""
    pass

class NoSuchRequestStatusException(AppException):
    """Нет такого статуса запроса"""
    pass

class EventNotEndException(AppException):
    """Событие еще не закончено"""
    pass