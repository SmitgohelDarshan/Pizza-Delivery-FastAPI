from decimal import Decimal

from app.models.category import Category
from app.models.pizza import Pizza
from tests.conftest import TestingSessionLocal
from app.models.user import User


def promote_user(email, role):
    db = TestingSessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        user.role = role
        db.commit()
    finally:
        db.close()


def create_order(client, token, pizza_id):
    response = client.post(
        "/orders/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "items": [
                {
                    "pizza_id": pizza_id,
                    "quantity": 1
                }
            ]
        }
    )
    return response

def register_and_login(client, email):
    client.post(
        "/users/register",
        json={
            "name": "Test Customer",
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



def create_test_pizza(available=True):
    db = TestingSessionLocal()

    try:
        category = db.query(Category).filter(
            Category.name == "Test Category"
        ).first()

        if category is None:
            category = Category(
                name="Test Category",
                description="Testing"
            )
            db.add(category)
            db.flush()

        pizza = Pizza(
            name="Test Margherita",
            price=Decimal("200.00"),
            available=available,
            category_id=category.id
        )

        db.add(pizza)
        db.commit()
        db.refresh(pizza)

        return pizza.id

    finally:
        db.close()


def test_create_order(client):
    token = register_and_login(client, "order@example.com")
    pizza_id = create_test_pizza()

    response = client.post(
        "/orders/",
        json={
            "items": [
                {
                    "pizza_id": pizza_id,
                    "quantity": 2
                }
            ]
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    assert response.json()["total_amount"] == "400.00"
    assert response.json()["status"] == "Pending"


def test_create_order_with_multiple_pizzas(client):
    token = register_and_login(client, "multiple@example.com")

    pizza1 = create_test_pizza()
    pizza2 = create_test_pizza()

    response = client.post(
        "/orders/",
        json={
            "items": [
                {"pizza_id": pizza1, "quantity": 2},
                {"pizza_id": pizza2, "quantity": 1}
            ]
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    assert response.json()["total_amount"] == "600.00"
    assert len(response.json()["order_items"]) == 2


def test_create_order_with_unavailable_pizza(client):
    token = register_and_login(client, "unavailable@example.com")
    pizza_id = create_test_pizza(available=False)

    response = client.post(
        "/orders/",
        json={
            "items": [
                {"pizza_id": pizza_id, "quantity": 1}
            ]
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 409


def test_create_order_with_invalid_pizza(client):
    token = register_and_login(client, "invalidpizza@example.com")

    response = client.post(
        "/orders/",
        json={
            "items": [
                {"pizza_id": 9999, "quantity": 1}
            ]
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404


def test_create_order_with_invalid_quantity(client):
    token = register_and_login(client, "quantity@example.com")
    pizza_id = create_test_pizza()

    response = client.post(
        "/orders/",
        json={
            "items": [
                {"pizza_id": pizza_id, "quantity": 0}
            ]
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422


def test_customer_can_only_view_own_order(client):
    token1 = register_and_login(client, "customer1@example.com")
    token2 = register_and_login(client, "customer2@example.com")

    pizza_id = create_test_pizza()

    order_response = create_order(client, token1, pizza_id)
    order_id = order_response.json()["id"]

    # Owner can view the order
    response = client.get(
        f"/orders/{order_id}",
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert response.status_code == 200

    # Another customer cannot view it
    response = client.get(
        f"/orders/{order_id}",
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert response.status_code == 404


def test_customer_can_only_see_own_orders(client):
    token1 = register_and_login(client, "customer3@example.com")
    token2 = register_and_login(client, "customer4@example.com")

    pizza_id = create_test_pizza()
    create_order(client, token1, pizza_id)

    response = client.get(
        "/orders/",
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 200
    assert response.json() == []


def test_customer_can_cancel_pending_order(client):
    token = register_and_login(client, "cancel@example.com")
    pizza_id = create_test_pizza()

    order_response = create_order(client, token, pizza_id)
    order_id = order_response.json()["id"]

    response = client.patch(
        f"/orders/{order_id}/cancel",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Cancelled"


def test_customer_cannot_cancel_preparing_order(client):
    token = register_and_login(client, "preparing@example.com")
    pizza_id = create_test_pizza()

    order_response = create_order(client, token, pizza_id)
    order_id = order_response.json()["id"]

    # Update status directly in the test database
    db = TestingSessionLocal()
    try:
        from app.models.order import Order

        order = db.query(Order).filter(Order.id == order_id).first()
        order.status = "Preparing"
        db.commit()
    finally:
        db.close()

    response = client.patch(
        f"/orders/{order_id}/cancel",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 409


def test_customer_cannot_update_order_status(client):
    token = register_and_login(client, "statuscustomer@example.com")
    pizza_id = create_test_pizza()

    order_response = create_order(client, token, pizza_id)
    order_id = order_response.json()["id"]

    response = client.patch(
        f"/orders/{order_id}/status",
        headers={"Authorization": f"Bearer {token}"},
        json={"status": "Confirmed"}
    )

    assert response.status_code == 403


def test_staff_can_update_order_status(client):
    customer_token = register_and_login(client, "orderowner@example.com")
    staff_email = "staff@example.com"
    staff_token = register_and_login(client, staff_email)

    promote_user(staff_email, "staff")

    # Log in again to obtain a token after promotion.
    staff_response = client.post(
        "/users/login",
        json={
            "email": staff_email,
            "password": "password123"
        }
    )
    staff_token = staff_response.json()["access_token"]

    pizza_id = create_test_pizza()
    order_response = create_order(client, customer_token, pizza_id)
    order_id = order_response.json()["id"]

    response = client.patch(
        f"/orders/{order_id}/status",
        headers={"Authorization": f"Bearer {staff_token}"},
        json={"status": "Confirmed"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Confirmed"


def test_invalid_order_status_transition(client):
    customer_token = register_and_login(
        client, "transitionowner@example.com"
    )

    staff_email = "transitionstaff@example.com"
    register_and_login(client, staff_email)
    promote_user(staff_email, "staff")

    staff_response = client.post(
        "/users/login",
        json={
            "email": staff_email,
            "password": "password123"
        }
    )
    staff_token = staff_response.json()["access_token"]

    pizza_id = create_test_pizza()
    order_response = create_order(client, customer_token, pizza_id)
    order_id = order_response.json()["id"]

    # Pending -> Preparing is not a valid direct transition.
    response = client.patch(
        f"/orders/{order_id}/status",
        headers={"Authorization": f"Bearer {staff_token}"},
        json={"status": "Preparing"}
    )

    assert response.status_code == 409