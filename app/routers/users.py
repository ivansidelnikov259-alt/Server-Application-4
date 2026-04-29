from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel
from itertools import count
from threading import Lock
from app.exceptions import CustomExceptionA, CustomExceptionB
from app.schemas import User

router = APIRouter(prefix="/users", tags=["users"])

# In-memory storage
db: dict[int, dict] = {}
_id_seq = count(start=1)
_id_lock = Lock()

def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)

class UserIn(BaseModel):
    username: str
    age: int

class UserOut(BaseModel):
    id: int
    username: str
    age: int

@router.post("/", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}

@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int):
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)

# Endpoints for custom exceptions
@router.get("/validate/{username}")
def validate_username(username: str):
    if len(username) < 3:
        raise CustomExceptionA("Username too short")
    if username == "admin":
        raise CustomExceptionB("Admin user cannot be accessed via this endpoint")
    return {"message": f"Valid username: {username}"}

@router.post("/register")
def register_user(user: User):
    # Validate user data
    if user.age <= 18:
        raise CustomExceptionA("User must be older than 18")
    if "@" not in user.email:
        raise CustomExceptionB("Invalid email format")
    return {"message": "User registered successfully", "user": user.model_dump()}