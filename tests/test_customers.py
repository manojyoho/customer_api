import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from customer_api.db import get_db
from customer_api.main import app
from customer_api.models import Base


@pytest.fixture
def client(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    Base.metadata.create_all(engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    engine.dispose()


def test_customer_crud(client):
    assert client.get("/health").json() == {"status": "ok"}

    created = client.post(
        "/customers",
        json={"name": "Ada Lovelace", "email": "ada@example.com", "city": "London"},
    )
    assert created.status_code == 201
    customer = created.json()
    assert customer["name"] == "Ada Lovelace"
    assert customer["city"] == "London"
    customer_id = customer["id"]

    assert client.get("/customers").json()[0]["id"] == customer_id
    assert client.get(f"/customers/{customer_id}").status_code == 200

    updated = client.patch(f"/customers/{customer_id}", json={"city": "Oxford"})
    assert updated.status_code == 200
    assert updated.json()["city"] == "Oxford"
    assert updated.json()["name"] == "Ada Lovelace"

    assert client.delete(f"/customers/{customer_id}").status_code == 204
    assert client.get(f"/customers/{customer_id}").status_code == 404


def test_duplicate_email_and_invalid_updates(client):
    customer = {"name": "Grace Hopper", "email": "grace@example.com"}
    assert client.post("/customers", json=customer).status_code == 201
    assert client.post("/customers", json=customer).status_code == 409

    customer_id = client.get("/customers").json()[0]["id"]
    assert client.patch(f"/customers/{customer_id}", json={}).status_code == 422
    assert client.patch(f"/customers/{customer_id}", json={"city": None}).status_code == 422
