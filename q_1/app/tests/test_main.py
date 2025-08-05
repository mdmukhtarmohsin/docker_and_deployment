import os
import pytest
from fastapi.testclient import TestClient
from app.main import app

# Set up the test client for the FastAPI application
client = TestClient(app)

@pytest.fixture(scope="module")
def test_app():
    """Fixture to set up the test application."""
    yield client

def test_read_main(test_app):
    """Test the root endpoint."""
    response = test_app.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Restaurant Menu System!"}

def test_create_item(test_app):
    """Test creating a new menu item."""
    response = test_app.post("/items/", json={"name": "Pizza", "price": 9.99})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "name": "Pizza", "price": 9.99}

def test_get_item(test_app):
    """Test retrieving a menu item."""
    response = test_app.get("/items/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Pizza", "price": 9.99}

def test_update_item(test_app):
    """Test updating a menu item."""
    response = test_app.put("/items/1", json={"name": "Pizza", "price": 10.99})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Pizza", "price": 10.99}

def test_delete_item(test_app):
    """Test deleting a menu item."""
    response = test_app.delete("/items/1")
    assert response.status_code == 204

def test_get_nonexistent_item(test_app):
    """Test retrieving a non-existent menu item."""
    response = test_app.get("/items/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}

def test_create_item_invalid(test_app):
    """Test creating an item with invalid data."""
    response = test_app.post("/items/", json={"name": "", "price": -5})
    assert response.status_code == 422
    assert "value is not a valid float" in response.json()["detail"][0]["msg"]