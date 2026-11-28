import os

# MUHIM: app import qilinishidan OLDIN test bazasini o'rnatamiz,
# shunda testlar hech qachon asosiy (shop_db) bazaga tegmaydi.
TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql+psycopg://postgres:12345678@localhost:5432/shop_test_db",
)
os.environ["DATABASE_URL"] = TEST_DATABASE_URL

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.database import Base, engine  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def olma(client):
    response = client.post("/items/", json={"name": "Olma", "price": 12000})
    return response.json()
