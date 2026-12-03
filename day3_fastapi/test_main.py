import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from main import app, get_session


@pytest.fixture(name="client")
def client_fixture():
    # Isolated in-memory database for every test
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def override_get_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Day 3" in response.json()["message"]


def test_create_item(client):
    response = client.post("/items", json={"name": "Pen", "price": 1.5})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Pen"
    assert data["price"] == 1.5


def test_create_item_validation_error(client):
    response = client.post("/items", json={"name": "Bad", "price": -5})
    assert response.status_code == 422


def test_list_items(client):
    client.post("/items", json={"name": "A", "price": 1})
    client.post("/items", json={"name": "B", "price": 2})
    response = client.get("/items")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_item(client):
    created = client.post("/items", json={"name": "Book", "price": 10}).json()
    response = client.get(f"/items/{created['id']}")
    assert response.status_code == 200
    assert response.json()["name"] == "Book"


def test_get_item_not_found(client):
    assert client.get("/items/999").status_code == 404


def test_update_item(client):
    created = client.post("/items", json={"name": "Cup", "price": 5}).json()
    response = client.put(f"/items/{created['id']}", json={"price": 7.5})
    assert response.status_code == 200
    assert response.json()["price"] == 7.5
    assert response.json()["name"] == "Cup"


def test_delete_item(client):
    created = client.post("/items", json={"name": "Hat", "price": 3}).json()
    assert client.delete(f"/items/{created['id']}").status_code == 204
    assert client.get(f"/items/{created['id']}").status_code == 404
