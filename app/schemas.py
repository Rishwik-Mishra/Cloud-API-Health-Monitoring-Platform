from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class APICreate(BaseModel):
    url: str

class APIResponse(BaseModel):
    id: int
    url: str
    created_at: datetime

    class Config:
        from_attributes = True