from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Register ke waqt user yeh data bhejega
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

# Login ke waqt
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Response mein user ka data (password nahi bhejenge!)
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Token response
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"