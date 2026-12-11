from app.services.security import create_access_token
from jose import jwt
from app.services.security import SECRET_KEY, ALGORITHM
from datetime import datetime, timezone
from app.services.security import get_current_user_id
from fastapi import HTTPException
import pytest
from app.services.security import hash_password, verify_password
def test_create_access_token_returns_string():
    token = create_access_token({"sub": "1"})

    assert isinstance(token, str)
    assert len(token) > 0
def test_access_token_contains_user_data():
    token = create_access_token({"sub": "1"})

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    assert payload["sub"] == "1"
    assert "exp" in payload
def test_access_token_has_expiration():
    token = create_access_token({"sub": "1"})

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    expiration = datetime.fromtimestamp(
        payload["exp"],
        tz=timezone.utc
    )

    assert expiration > datetime.now(timezone.utc)
def test_get_current_user_id_from_valid_token():
    token = create_access_token({"sub": "1"})

    user_id = get_current_user_id(token)

    assert user_id == 1
def test_get_current_user_id_rejects_invalid_token():
    import pytest

    with pytest.raises(HTTPException) as exc_info:
        get_current_user_id("invalid.token.value")

    assert exc_info.value.status_code == 401
def test_get_current_user_id_rejects_missing_user_id():
    token = create_access_token({"role": "user"})

    with pytest.raises(HTTPException) as exc_info:
        get_current_user_id(token)

    assert exc_info.value.status_code == 401
def test_password_hashing_and_verification():
    password = "TestPassword123"

    hashed_password = hash_password(password)

    assert hashed_password != password
    assert verify_password(password, hashed_password) is True
    assert verify_password("WrongPassword123", hashed_password) is False