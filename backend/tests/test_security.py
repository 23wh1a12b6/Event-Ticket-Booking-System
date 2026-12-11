from app.services.security import create_access_token
from jose import jwt
from app.services.security import SECRET_KEY, ALGORITHM
from datetime import datetime, timezone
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