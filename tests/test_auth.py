"""API tests for registration, login and protected endpoints."""


def test_register_success(client):
    response = client.post(
        "/auth/register",
        json={"email": "New.User@Example.com", "full_name": "New User", "password": "Password123"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "new.user@example.com"  # stored in lower case
    assert body["role"] == "customer"
    assert "password" not in body and "hashed_password" not in body


def test_register_duplicate_email_returns_409(client):
    payload = {"email": "dup@example.com", "full_name": "Dup User", "password": "Password123"}
    assert client.post("/auth/register", json=payload).status_code == 201
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 409


def test_register_invalid_data_returns_422(client):
    response = client.post(
        "/auth/register", json={"email": "not-an-email", "full_name": "X", "password": "short"}
    )
    assert response.status_code == 422


def test_login_success_returns_token(client):
    client.post(
        "/auth/register",
        json={"email": "login@example.com", "full_name": "Login User", "password": "Password123"},
    )
    response = client.post("/auth/login", data={"username": "login@example.com", "password": "Password123"})
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_login_wrong_password_returns_401(client):
    client.post(
        "/auth/register",
        json={"email": "login@example.com", "full_name": "Login User", "password": "Password123"},
    )
    response = client.post("/auth/login", data={"username": "login@example.com", "password": "WrongPass1"})
    assert response.status_code == 401


def test_login_unknown_user_returns_401(client):
    response = client.post("/auth/login", data={"username": "nobody@example.com", "password": "Password123"})
    assert response.status_code == 401


def test_me_requires_token(client):
    assert client.get("/auth/me").status_code == 401


def test_me_with_invalid_token_returns_401(client):
    response = client.get("/auth/me", headers={"Authorization": "Bearer not-a-real-token"})
    assert response.status_code == 401


def test_me_returns_logged_in_user(client, customer_headers):
    response = client.get("/auth/me", headers=customer_headers)
    assert response.status_code == 200
    assert response.json()["email"] == "customer@test.com"
