import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.database import SessionLocal, engine, Base

@pytest.fixture
async def client():
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
    
    # Clean up
    Base.metadata.drop_all(bind=engine)

@pytest.mark.asyncio
async def test_create_product(client):
    response = await client.post("/products/", json={
        "title": "Test Product",
        "price": 99.99,
        "count": 10
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Product"
    assert data["price"] == 99.99
    assert data["count"] == 10
    assert "id" in data
    assert data["description"] == ""

@pytest.mark.asyncio
async def test_get_products(client):
    # Create two products
    await client.post("/products/", json={"title": "Product 1", "price": 10.0, "count": 5})
    await client.post("/products/", json={"title": "Product 2", "price": 20.0, "count": 3})
    
    response = await client.get("/products/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2

@pytest.mark.asyncio
async def test_get_single_product(client):
    create_response = await client.post("/products/", json={
        "title": "Single Product",
        "price": 49.99,
        "count": 7
    })
    product_id = create_response.json()["id"]
    
    response = await client.get(f"/products/{product_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Single Product"
    assert data["id"] == product_id

@pytest.mark.asyncio
async def test_get_nonexistent_product(client):
    response = await client.get("/products/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"

@pytest.mark.asyncio
async def test_update_description(client):
    create_response = await client.post("/products/", json={
        "title": "Update Test",
        "price": 75.0,
        "count": 2
    })
    product_id = create_response.json()["id"]
    
    response = await client.patch(f"/products/{product_id}/description", json={
        "description": "New description text"
    })
    assert response.status_code == 200
    assert response.json()["description"] == "New description text"