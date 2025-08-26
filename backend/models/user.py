from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum

class UserStatus(str, Enum):
    ACTIVE = "active"
    BLOCKED = "blocked"
    FLAGGED = "flagged"

class User(BaseModel):
    id: Optional[str] = None
    email: EmailStr
    username: str
    status: UserStatus = UserStatus.ACTIVE
    created_at: datetime
    updated_at: Optional[datetime] = None
    comment_count: int = 0
    flagged_count: int = 0
    blocked_until: Optional[datetime] = None

class UserCreate(BaseModel):
    email: EmailStr
    username: str

class UserUpdate(BaseModel):
    status: Optional[UserStatus] = None
    blocked_until: Optional[datetime] = None
