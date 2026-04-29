import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
from app.main import app
from itertools import count

fake = Faker()

def reset_db():
    from app.routers import users
    users.db.clear()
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
async def test_create_user_with_faker(client):
    username = fake.user_name()
    age = fake.random_int(min=19, max=100)
    
    response = await client.post("/users/", json={"username": username, "age": age})
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == username
    assert data["age"] == age

@pytest.mark.asyncio
async def test_multiple_users_with_faker(client):
    users_created = []
    for _ in range(5):
        username = fake.user_name()
        age = fake.random_int(min=19, max=100)
        response = await client.post("/users/", json={"username": username, "age": age})
        assert response.status_code == 201
        users_created.append(response.json())
    
    assert len(users_created) == 5
    
    for user in users_created:
        get_response = await client.get(f"/users/{user['id']}")
        assert get_response.status_code == 200
        assert get_response.json()["username"] == user["username"]

@pytest.mark.asyncio
async def test_boundary_values_with_faker(client):
    valid_username = fake.user_name()[:10]
    response = await client.post("/users/", json={
        "username": valid_username,
        "age": 19
    })
    assert response.status_code == 201

@pytest.mark.asyncio
async def test_unique_usernames_with_faker(client):
    usernames = set()
    for _ in range(10):
        username = fake.unique.user_name()
        usernames.add(username)
        response = await client.post("/users/", json={"username": username, "age": 25})
        assert response.status_code == 201
    
    assert len(usernames) == 10