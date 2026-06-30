from app.core.security import (
    create_access_token,
    decode_token,
    hash_password,
    verify_password,
)


def test_hash_password_not_equal_to_plain() -> None:
    password = "secret_password"
    hashed = hash_password(password)
    assert hashed != password


def test_verify_password_correct_and_incorrect() -> None:
    password = "secret_password"
    hashed = hash_password(password)
    assert verify_password(password, hashed) is True
    assert verify_password("wrong_password", hashed) is False


def test_create_and_decode_access_token_payload() -> None:
    token = create_access_token(user_id=42, role="user")
    payload = decode_token(token)
    assert payload["sub"] == "42"
    assert payload["role"] == "user"
    assert "iat" in payload
    assert "exp" in payload
