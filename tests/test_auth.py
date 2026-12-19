from app.models.user import User
from tests.conftest import TestingSessionLocal


def register_and_login(client, email, password="password123"):
    client.post(
        "/users/register",
        json={
            "name": "Test User",
            "email": email,
            "password": password
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": password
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


def test_users_me_without_token(client):
    response = client.get("/users/me")

    assert response.status_code == 401


def test_users_me_with_valid_token(client):
    token = register_and_login(client, "customer@example.com")

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "customer@example.com"
    assert response.json()["role"] == "customer"


def test_admin_endpoint_forbidden_for_customer(client):
    token = register_and_login(client, "customer@example.com")

    response = client.post(
        "/categories/",
        json={
            "name": "Test Category",
            "description": "Testing category"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403


def test_admin_can_create_category(client):
    token = register_and_login(client, "admin@example.com")

    promote_user("admin@example.com", "admin")

    response = client.post(
        "/categories/",
        json={
            "name": "Premium",
            "description": "Premium pizza collection"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Premium"


def test_staff_cannot_create_category(client):
    token = register_and_login(client, "staff@example.com")

    promote_user("staff@example.com", "staff")

    response = client.post(
        "/categories/",
        json={
            "name": "Staff Category",
            "description": "Testing staff permissions"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403


def test_admin_can_get_all_orders(client):
    token = register_and_login(client, "admin2@example.com")
    promote_user("admin2@example.com", "admin")

    response = client.get(
        "/orders/all",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200


def test_staff_can_get_all_orders(client):
    token = register_and_login(client, "staff2@example.com")
    promote_user("staff2@example.com", "staff")

    response = client.get(
        "/orders/all",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200