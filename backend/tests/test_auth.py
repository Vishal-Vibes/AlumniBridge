import pytest

from app import create_app
from app.core.extensions import db


@pytest.fixture()
def client():
    app = create_app()
    app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI="sqlite://",
        JWT_SECRET_KEY="test-jwt-secret",
        SECRET_KEY="test-secret",
    )
    with app.app_context():
        db.create_all()
        with app.test_client() as test_client:
            yield test_client
        db.session.remove()
        db.drop_all()


def register(client, **overrides):
    payload = {
        "full_name": "Sample Student",
        "email": "student@example.com",
        "password": "strong-password-123",
        "role": "student",
    }
    payload.update(overrides)
    return client.post("/api/v1/auth/register", json=payload)


def test_register_and_read_current_user(client):
    response = register(client)
    assert response.status_code == 201
    body = response.get_json()
    assert body["user"]["email"] == "student@example.com"
    assert body["user"]["role"] == "student"
    assert body["access_token"]

    me = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {body['access_token']}"},
    )
    assert me.status_code == 200
    assert me.get_json()["user"]["id"] == body["user"]["id"]


def test_registration_normalises_email(client):
    response = register(client, email="  STUDENT@EXAMPLE.COM ")
    assert response.status_code == 201
    assert response.get_json()["user"]["email"] == "student@example.com"


def test_duplicate_email_is_rejected(client):
    assert register(client).status_code == 201
    response = register(client, full_name="Another Student")
    assert response.status_code == 409
    assert response.get_json()["error"]["code"] == "EMAIL_EXISTS"


@pytest.mark.parametrize("role", ["admin", "faculty", "parent", "", None])
def test_public_registration_cannot_assign_privileged_roles(client, role):
    response = register(client, role=role)
    assert response.status_code == 400
    assert response.get_json()["error"]["code"] == "INVALID_ROLE"


@pytest.mark.parametrize(
    "overrides",
    [
        {"full_name": " "},
        {"full_name": "x" * 121},
        {"email": "not-an-email"},
        {"password": "short"},
        {"password": "x" * 129},
    ],
)
def test_invalid_registration_fields_are_rejected(client, overrides):
    response = register(client, **overrides)
    assert response.status_code == 400


def test_login_and_invalid_password(client):
    assert register(client).status_code == 201
    ok = client.post(
        "/api/v1/auth/login",
        json={"email": "STUDENT@example.com", "password": "strong-password-123"},
    )
    assert ok.status_code == 200
    bad = client.post(
        "/api/v1/auth/login",
        json={"email": "student@example.com", "password": "incorrect-password"},
    )
    assert bad.status_code == 401


def test_login_rejects_malformed_json_shape(client):
    response = client.post(
        "/api/v1/auth/login",
        data='["not", "an", "object"]',
        content_type="application/json",
    )
    assert response.status_code == 400


def test_me_requires_authentication(client):
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401
