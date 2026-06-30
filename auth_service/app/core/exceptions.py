from typing import Optional
from fastapi import HTTPException

class BaseHTTPException(HTTPException):
    def __init__(
        self,
        status_code: int,
        detail: str,
        headers: Optional[dict[str, str]] = None,
    ) -> None:
        super().__init__(status_code=status_code, detail=detail, headers=headers)


class UserAlreadyExistsError(BaseHTTPException):
    def __init__(self, detail: str = "User with this email already exists") -> None:
        super().__init__(status_code=409, detail=detail)


class InvalidCredentialsError(BaseHTTPException):
    def __init__(self, detail: str = "Incorrect email or password") -> None:
        super().__init__(
            status_code=401,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class InvalidTokenError(BaseHTTPException):
    def __init__(self, detail: str = "Invalid token") -> None:
        super().__init__(
            status_code=401,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class TokenExpiredError(BaseHTTPException):
    def __init__(self, detail: str = "Token has expired") -> None:
        super().__init__(
            status_code=401,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class UserNotFoundError(BaseHTTPException):
    def __init__(self, detail: str = "User not found") -> None:
        super().__init__(status_code=404, detail=detail)


class PermissionDeniedError(BaseHTTPException):
    def __init__(self, detail: str = "Permission denied") -> None:
        super().__init__(status_code=403, detail=detail)
