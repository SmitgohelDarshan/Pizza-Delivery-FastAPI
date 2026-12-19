from app.models.category import Category
from app.models.user import User
from tests.conftest import TestingSessionLocal


def register_and_login(client, email):
    client.post(
        "/users/register",
        json={
            "name": "Test User",
            "email": email,
            "password": "password123"
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": "password123"
        }
    )

    return response.json()["access_token"]


def promote_user(email, role):
    db = TestingSessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        user.role = role
        db.commit()
    finally:
        db.close()


def test_get_categories(client):
    response = client.get("/categories/")

    assert response.status_code == 200
    assert response.json() == []


def test_admin_can_create_category(client):
    email = "categoryadmin@example.com"
    register_and_login(client, email)
    promote_user(email, "admin")

    login_response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": "password123"
        }
    )
    token = login_response.json()["access_token"]

    response = client.post(
        "/categories/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Premium",
            "description": "Premium pizza collection"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Premium"


def test_customer_cannot_create_category(client):
    token = register_and_login(client, "categorycustomer@example.com")

    response = client.post(
        "/categories/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Special",
            "description": "Special pizza collection"
        }
    )

    assert response.status_code == 403


def test_duplicate_category_not_allowed(client):
    email = "duplicateadmin@example.com"
    register_and_login(client, email)
    promote_user(email, "admin")

    login_response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": "password123"
        }
    )
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    category_data = {
        "name": "Classic",
        "description": "Classic pizzas"
    }

    first_response = client.post(
        "/categories/",
        headers=headers,
        json=category_data
    )

    second_response = client.post(
        "/categories/",
        headers=headers,
        json=category_data
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409