from app.database import get_db
from app.models import User
from app.services.security import verify_password
def test_register_endpoint_exists(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "navya",
            "email": "navya@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 201
def test_register_requires_all_fields(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "navya"
        }
    )

    assert response.status_code == 422
def test_register_rejects_invalid_email(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "navya",
            "email": "invalid-email",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 422
def test_register_rejects_duplicate_email(client):
    user_data = {
        "username": "navya",
        "email": "navya@example.com",
        "password": "TestPassword123"
    }

    first_response = client.post(
        "/api/auth/register",
        json=user_data
    )

    second_response = client.post(
        "/api/auth/register",
        json={
            **user_data,
            "username": "another_user"
        }
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
def test_register_stores_hashed_password(client):
    password = "TestPassword123"

    response = client.post(
        "/api/auth/register",
        json={
            "username": "secure_user",
            "email": "secure@example.com",
            "password": password
        }
    )

    assert response.status_code == 201

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = db.query(User).filter(
            User.email == "secure@example.com"
        ).first()

        assert user is not None
        assert user.hashed_password != password
        assert verify_password(password, user.hashed_password)
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_login_endpoint_exists(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "navya",
            "email": "navya@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "navya@example.com",
            "password": "TestPassword123"
        }
    )
    assert response.status_code == 200
def test_login_rejects_incorrect_password(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "navya",
            "email": "navya@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "navya@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401
def test_login_rejects_unregistered_email(client):
    response = client.post(
        "/api/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 401
def test_login_returns_access_token(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "navya",
            "email": "navya@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "navya@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"
def test_register_assigns_default_user_role(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 201

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = db.query(User).filter(
            User.email == "newuser@example.com"
        ).first()

        assert user.role == "user"
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_register_does_not_allow_admin_role(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "normaluser",
            "email": "normal@example.com",
            "password": "TestPassword123",
            "role": "admin"
        }
    )

    assert response.status_code == 201

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = db.query(User).filter(
            User.email == "normal@example.com"
        ).first()

        assert user.role == "user"
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_register_rejects_empty_username(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "   ",
            "email": "empty@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 422
def test_login_returns_user_role(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "roleuser",
            "email": "roleuser@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "roleuser@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200
    assert response.json()["role"] == "user"