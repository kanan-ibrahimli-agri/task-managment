from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_register():
    email = f"{uuid4()}@test.com"

    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "password123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == email
    assert "id" in data



def test_login():
    email = f"{uuid4()}@test.com"

    client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "password123",
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "password123",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"



def test_me():
    email = f"{uuid4()}@test.com"

    client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "password123",
        },
    )

    login = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "password123",
        },
    )

    token = login.json()["access_token"]

    response = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == email