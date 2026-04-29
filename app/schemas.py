from pydantic import BaseModel, Field, EmailStr, constr, conint
from typing import Optional

# Product schemas
class ProductBase(BaseModel):
    title: str
    price: float
    count: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    description: str

class ProductResponse(ProductBase):
    id: int
    description: str

    class Config:
        from_attributes = True

# User schemas for validation task
class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: conint(gt=18)  # greater than 18
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = 'Unknown'