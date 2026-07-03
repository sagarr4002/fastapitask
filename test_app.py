import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app

# Use a separate test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_sql_app.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(autouse=True)
def setup_database():
    # Create tables
    Base.metadata.create_all(bind=engine)
    yield
    # Drop tables after tests finish
    Base.metadata.drop_all(bind=engine)
    # Clean up test database file if exists
    if os.path.exists("./test_sql_app.db"):
        try:
            os.remove("./test_sql_app.db")
        except PermissionError:
            pass

client = TestClient(app)

def test_crud_flow():
    # 1. Verify GET /items initially empty
    response = client.get("/items")
    assert response.status_code == 200
    assert response.json() == []

    # 2. Verify POST /items creation
    product_data = {
        "name": "Test Product",
        "description": "Test Description",
        "price": 10.99,
        "in_stock": True
    }
    response = client.post("/items", json=product_data)
    assert response.status_code == 201
    res_data = response.json()
    assert res_data["name"] == product_data["name"]
    assert res_data["description"] == product_data["description"]
    assert res_data["price"] == product_data["price"]
    assert res_data["in_stock"] == product_data["in_stock"]
    assert "id" in res_data
    product_id = res_data["id"]

    # 3. Verify POST validation constraint (empty name)
    invalid_product_name = {
        "name": "",
        "description": "Test Description",
        "price": 10.99,
        "in_stock": True
    }
    response = client.post("/items", json=invalid_product_name)
    assert response.status_code == 422

    # 4. Verify POST validation constraint (non-positive price)
    invalid_product_price = {
        "name": "Invalid Price Product",
        "description": "Test Description",
        "price": -5.0,
        "in_stock": True
    }
    response = client.post("/items", json=invalid_product_price)
    assert response.status_code == 422

    # 5. Verify GET /items/{id}
    response = client.get(f"/items/{product_id}")
    assert response.status_code == 200
    assert response.json()["id"] == product_id

    # 6. Verify GET /items/{id} not found
    response = client.get("/items/9999")
    assert response.status_code == 404

    # 7. Verify PUT /items/{id} update
    update_data = {
        "name": "Updated Product Name",
        "price": 15.50
    }
    response = client.put(f"/items/{product_id}", json=update_data)
    assert response.status_code == 200
    res_data = response.json()
    assert res_data["name"] == "Updated Product Name"
    assert res_data["price"] == 15.50
    # verify untouched fields persist
    assert res_data["description"] == "Test Description"
    assert res_data["in_stock"] is True

    # 8. Verify PUT /items/{id} not found
    response = client.put("/items/9999", json=update_data)
    assert response.status_code == 404

    # 9. Verify DELETE /items/{id} delete
    response = client.delete(f"/items/{product_id}")
    assert response.status_code == 200
    assert response.json() == {"message": "Product successfully deleted"}

    # 10. Verify GET /items/{id} returns 404 after deletion
    response = client.get(f"/items/{product_id}")
    assert response.status_code == 404

    # 11. Verify DELETE /items/{id} not found
    response = client.delete("/items/9999")
    assert response.status_code == 404
