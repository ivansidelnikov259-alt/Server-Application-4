import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from itertools import count

# In-memory storage reset helper
def reset_db():
    from app.routers import users
    users.db.clear()
    # Просто обновляем счётчик
    import app.routers.users as users_module
    users_module._id_seq = count(start=1)

@pytest.fixture
async def client():
    reset_db()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
    reset_db()

@pytest.mark.asyncio
async def test_create_user_success(client):
    response = await client.post("/users/", json={"username": "john_doe", "age": 25})
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["username"] == "john_doe"
    assert data["age"] == 25

@pytest.mark.asyncio
async def test_get_existing_user(client):
    create_response = await client.post("/users/", json={"username": "jane_doe", "age": 30})
    user_id = create_response.json()["id"]
    
    get_response = await client.get(f"/users/{user_id}")
    assert get_response.status_code == 200
    data = get_response.json()
    assert data["id"] == user_id
    assert data["username"] == "jane_doe"
    assert data["age"] == 30

@pytest.mark.asyncio
async def test_get_nonexistent_user(client):
    response = await client.get("/users/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

@pytest.mark.asyncio
async def test_delete_existing_user(client):
    create_response = await client.post("/users/", json={"username": "to_delete", "age": 40})
    user_id = create_response.json()["id"]
    
    delete_response = await client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 204
    
    get_response = await client.get(f"/users/{user_id}")
    assert get_response.status_code == 404

@pytest.mark.asyncio
async def test_delete_nonexistent_user(client):
    response = await client.delete("/users/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

@pytest.mark.asyncio
async def test_delete_already_deleted_user(client):
    create_response = await client.post("/users/", json={"username": "delete_twice", "age": 35})
    user_id = create_response.json()["id"]
    
    first_delete = await client.delete(f"/users/{user_id}")
    assert first_delete.status_code == 204
    
    second_delete = await client.delete(f"/users/{user_id}")
    assert second_delete.status_code == 404