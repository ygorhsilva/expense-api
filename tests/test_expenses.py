import pytest

VALID_EXPENSE = {
    "amount": 42.5,
    "description": "Lunch",
    "category": "food",
    "date": "2026-12-21",
    "currency": "BRL",
}


@pytest.fixture
def created_expense(client):
    response = client.post("/expenses", json=VALID_EXPENSE)
    return response.json()


def test_create_expense_returns_201_and_the_created_expense(client):
    response = client.post("/expenses", json=VALID_EXPENSE)

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["description"] == "Lunch"


def test_list_expenses_returns_empty_list_when_none_exist(client):
    response = client.get("/expenses")

    assert response.status_code == 200
    assert response.json() == []


def test_list_expenses_returns_one_item_after_creation(client, created_expense):
    response = client.get("/expenses")

    assert response.status_code == 200
    assert response.json() == [created_expense]


def test_get_expense_by_id_returns_the_expense(client, created_expense):
    response = client.get(f"/expenses/{created_expense['id']}")

    assert response.status_code == 200
    assert response.json() == created_expense


def test_get_expense_with_unknown_id_returns_404(client):
    response = client.get("/expenses/999")

    assert response.status_code == 404


def test_update_expense_returns_200_and_persists_new_data(client, created_expense):
    expense_id = created_expense["id"]
    new_data = {**VALID_EXPENSE, "description": "Dinner", "amount": 80.0}

    response = client.put(f"/expenses/{expense_id}", json=new_data)

    assert response.status_code == 200
    assert response.json()["id"] == expense_id

    stored = client.get(f"/expenses/{expense_id}")
    assert stored.status_code == 200
    assert stored.json()["description"] == "Dinner"
    assert stored.json()["amount"] == 80.0
    assert client.get("/expenses").status_code == 200


def test_update_expense_with_unknown_id_returns_404(client):
    response = client.put("/expenses/999", json=VALID_EXPENSE)

    assert response.status_code == 404


def test_delete_expense_returns_204_and_it_is_gone(client, created_expense):
    expense_id = created_expense["id"]

    response = client.delete(f"/expenses/{expense_id}")

    assert response.status_code == 204
    assert client.get(f"/expenses/{expense_id}").status_code == 404


def test_delete_expense_with_unknown_id_returns_404(client):
    response = client.delete("/expenses/999")

    assert response.status_code == 404


@pytest.mark.parametrize(
    "field, bad_value",
    [
        ("amount", -5),
        ("amount", 0),
        ("description", "")
    ],
)

def test_create_expense_with_invalid_field_returns_422(client, field, bad_value):
    payload = {**VALID_EXPENSE, field: bad_value}

    response = client.post("/expenses", json=payload)

    assert response.status_code == 422

def test_create_expense_missing_category_returns_422(client):
    payload = {k: v for k, v in VALID_EXPENSE.items() if k != "category"}

    response = client.post("/expenses", json=payload)

    assert response.status_code == 422


def test_create_expense_invalid_date_returns_422(client):
    payload = {**VALID_EXPENSE, "date": "not-a-date"}

    response = client.post("/expenses", json=payload)

    assert response.status_code == 422

