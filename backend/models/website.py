from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime

class Website(BaseModel):
    id: Optional[str] = None
    name: str
    domain: HttpUrl
    owner_email: str
    api_key: str
    is_active: bool = True
    total_comments: int = 0
    blocked_comments: int = 0
    approved_comments: int = 0
    created_at: datetime
    updated_at: Optional[datetime] = None

class WebsiteCreate(BaseModel):
    name: str
    domain: HttpUrl
    owner_email: str

class WebsiteUpdate(BaseModel):
    name: Optional[str] = None
    is_active: Optional[bool] = None
