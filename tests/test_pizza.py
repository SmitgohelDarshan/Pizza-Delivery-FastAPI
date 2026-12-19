def test_get_all_pizzas(client):
    response = client.get("/pizzas/")

    assert response.status_code == 200
    assert response.json() == []


def test_get_nonexistent_pizza(client):
    response = client.get("/pizzas/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Pizza with ID 9999 not found"
