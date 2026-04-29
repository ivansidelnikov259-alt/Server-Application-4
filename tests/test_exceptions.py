import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_custom_exception_a(client):
    response = await client.get("/users/validate/a")
    assert response.status_code == 400
    data = response.json()
    assert "CustomExceptionA" in data["error_type"]

@pytest.mark.asyncio
async def test_custom_exception_b(client):
    response = await client.get("/users/validate/admin")
    assert response.status_code == 404
    data = response.json()
    assert "CustomExceptionB" in data["error_type"]

@pytest.mark.asyncio
async def test_validation_error_age(client):
    response = await client.post("/users/register", json={
        "username": "testuser",
        "age": 18,
        "email": "test@example.com",
        "password": "password123"
    })
    # Pydantic возвращает 422, а не 400
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_validation_error_email(client):
    response = await client.post("/users/register", json={
        "username": "testuser",
        "age": 25,
        "email": "invalid-email",
        "password": "password123"
    })
    # Pydantic возвращает 422 при невалидном email
    assert response.status_code == 422