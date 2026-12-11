from unittest.mock import MagicMock

from app.models import User
from app.services.security import create_access_token
from app.dependencies import get_current_user


def test_get_current_user_returns_user_from_valid_token():
    user = User(
        id=1,
        username="navya",
        email="navya@example.com",
        hashed_password="hashed_password"
    )

    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = user

    token = create_access_token({"sub": str(user.id)})

    current_user = get_current_user(token=token, db=db)

    assert current_user == user
    assert current_user.id == 1
import pytest
from fastapi import HTTPException


def test_get_current_user_rejects_invalid_token():
    db = MagicMock()

    with pytest.raises(HTTPException) as exc_info:
        get_current_user(token="invalid.token.value", db=db)

    assert exc_info.value.status_code == 401
def test_get_current_user_rejects_nonexistent_user():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None

    token = create_access_token({"sub": "999"})

    with pytest.raises(HTTPException) as exc_info:
        get_current_user(token=token, db=db)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "User not found"
def test_require_admin_allows_admin_user():
    from app.dependencies import require_admin

    admin_user = User(
        id=1,
        username="admin",
        email="admin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    result = require_admin(current_user=admin_user)

    assert result == admin_user


def test_require_admin_rejects_regular_user():
    from app.dependencies import require_admin

    regular_user = User(
        id=2,
        username="normaluser",
        email="user@example.com",
        hashed_password="hashed_password",
        role="user"
    )

    with pytest.raises(HTTPException) as exc_info:
        require_admin(current_user=regular_user)

    assert exc_info.value.status_code == 403