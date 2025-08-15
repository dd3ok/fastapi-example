from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    email: str  # EmailStr에서 str로 변경
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[str] = None # EmailStr에서 str로 변경
    full_name: Optional[str] = None
    password: Optional[str] = None

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True