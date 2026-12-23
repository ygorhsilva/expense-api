import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.routers import expenses


@pytest.fixture(autouse=True)
def clean_db():
    expenses.expenses_db.clear()
    yield
    expenses.expenses_db.clear()


@pytest.fixture
def client():
    return TestClient(app)