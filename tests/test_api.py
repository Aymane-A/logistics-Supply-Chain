
from main import app


def test_home():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.json["status"] == "Application is running"


def test_get_modules():
    client = app.test_client()

    response = client.get("/api/modules")

    assert response.status_code == 200
    assert "Products" in response.json["modules"]


def test_add_product():
    client = app.test_client()

    response = client.post("/api/products", json={
        "sku": "TEST-001",
        "name": "Test Laptop",
        "price": 5000,
        "category": "Electronics"
    })

    assert response.status_code == 201
    assert response.json["message"] == "Product added successfully"


def test_get_products():
    client = app.test_client()

    response = client.get("/api/products")

    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_add_duplicate_product():
    client = app.test_client()

    data = {
        "sku": "TEST-002",
        "name": "Laptop",
        "price": 5000,
        "category": "Electronics"
    }

    first_response = client.post("/api/products", json=data)
    second_response = client.post("/api/products", json=data)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.json["error"] == "Product already exists"

def test_user_password_is_not_returned():
    client = app.test_client()

    client.post("/api/users", json={
        "first_name": "Test",
        "last_name": "User",
        "email": "test_api@example.com",
        "password": "123456"
    })

    response = client.get("/api/users")

    assert response.status_code == 200

    for user in response.json:
        assert "password" not in user

def test_add_duplicate_user():
    client = app.test_client()

    data = {
        "first_name": "Ali",
        "last_name": "Test",
        "email": "duplicate_api@example.com",
        "password": "123456"
    }

    first_response = client.post("/api/users", json=data)
    second_response = client.post("/api/users", json=data)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.json["error"] == "User already exists"

def test_add_duplicate_supplier():
    client = app.test_client()

    data = {
        "name": "Test Supplier",
        "email": "supplier@example.com",
        "phone": "0600000000",
        "address": "Tetouan"
    }

    first_response = client.post("/api/suppliers", json=data)
    second_response = client.post("/api/suppliers", json=data)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.json["error"] == "Supplier already exists"


def test_add_product_missing_field():
    client = app.test_client()

    response = client.post("/api/products", json={
        "name": "Test Laptop",
        "price": 5000,
        "category": "Electronics"
    })

    assert response.status_code == 400
    assert response.json["error"] == "Missing field: sku"


def test_add_product_without_json():
    client = app.test_client()

    response = client.post("/api/products")

    assert response.status_code == 400
    assert response.json["error"] == "JSON data is required"

def test_add_user_missing_field():
    client = app.test_client()

    response = client.post("/api/users", json={
        "first_name": "Test",
        "last_name": "User",
        "email": "missing_user@example.com"
    })

    assert response.status_code == 400
    assert response.json["error"] == "Missing field: password"


def test_add_user_without_json():
    client = app.test_client()

    response = client.post("/api/users")

    assert response.status_code == 400
    assert response.json["error"] == "JSON data is required"


def test_add_supplier_missing_name():
    client = app.test_client()

    response = client.post("/api/suppliers", json={
        "email": "missing_supplier@example.com"
    })

    assert response.status_code == 400
    assert response.json["error"] == "Missing field: name"


def test_add_supplier_without_json():
    client = app.test_client()

    response = client.post("/api/suppliers")

    assert response.status_code == 400
    assert response.json["error"] == "JSON data is required"