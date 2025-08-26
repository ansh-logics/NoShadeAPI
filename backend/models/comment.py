from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum

class CommentStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    BLOCKED = "blocked"

class ToxicityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Comment(BaseModel):
    id: Optional[str] = None
    content: str
    user_id: str
    website_id: str
    status: CommentStatus = CommentStatus.PENDING
    toxicity_score: Optional[float] = None
    toxicity_level: Optional[ToxicityLevel] = None
    flagged_categories: Optional[list[str]] = []
    ai_analysis: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    moderated_by: Optional[str] = None
    moderated_at: Optional[datetime] = None

class CommentCreate(BaseModel):
    content: str
    user_id: str
    website_id: str

class CommentUpdate(BaseModel):
    status: Optional[CommentStatus] = None
    moderated_by: Optional[str] = None
