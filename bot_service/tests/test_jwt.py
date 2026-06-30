from datetime import datetime, timedelta, timezone

import pytest
from jose import jwt

from app.core.config import settings
from app.core.jwt import decode_and_validate


def _make_token(sub: str = "42", role: str = "user") -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": sub,
        "role": role,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(hours=1)).timestamp()),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_alg)


def test_decode_and_validate_returns_sub() -> None:
    token = _make_token(sub="99", role="admin")
    payload = decode_and_validate(token)
    assert payload["sub"] == "99"
    assert payload["role"] == "admin"


def test_decode_and_validate_rejects_garbage() -> None:
    with pytest.raises(ValueError):
        decode_and_validate("not.a.jwt.token")
