from typing import Any
from jose import JWTError, jwt
from jose.exceptions import ExpiredSignatureError
from app.core.config import settings


def decode_and_validate(token: str) -> dict[str, Any]:
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_alg])
        if payload.get("sub") is None:
            raise ValueError("В токене отсутствует sub")
        return payload
    except ExpiredSignatureError:
        raise ValueError("Токен истёк") from None
    except JWTError as exc:
        raise ValueError(f"Неверный токен: {exc}") from exc
