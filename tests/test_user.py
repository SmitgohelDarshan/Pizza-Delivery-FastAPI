def test_user_registration(client):
    user_data = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    }

    response = client.post("/users/register", json=user_data)

    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"
    assert response.json()["role"] == "customer"

    # Password must never appear in the response
    assert "password" not in response.json()
    assert "password_hash" not in response.json()


def test_duplicate_email_registration(client):
    user_data = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    }

    first_response = client.post("/users/register", json=user_data)
    second_response = client.post("/users/register", json=user_data)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_user_login(client):
    user_data = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    }

    # Register user first
    client.post("/users/register", json=user_data)

    # Login with correct credentials
    response = client.post(
        "/users/login",
        json={
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_with_wrong_password(client):
    user_data = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    }

    client.post("/users/register", json=user_data)

    response = client.post(
        "/users/login",
        json={
            "email": "test@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
