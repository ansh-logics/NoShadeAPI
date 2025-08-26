from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class ModerationResponse(BaseModel):
    comment_id: str
    status: str
    toxicity_score: float
    toxicity_level: str
    flagged_categories: List[str]
    action_taken: str
    reasoning: str
    requires_review: bool

class CommentSubmissionResponse(BaseModel):
    success: bool
    comment_id: str
    status: str
    message: str
    moderation_result: Optional[ModerationResponse] = None

class DashboardStatsResponse(BaseModel):
    total_comments: int
    pending_review: int
    approved_comments: int
    rejected_comments: int
    blocked_comments: int
    toxicity_stats: Dict[str, int]

class UserStatsResponse(BaseModel):
    user_id: str
    total_comments: int
    flagged_comments: int
    toxicity_average: float
    status: str
    last_activity: datetime

class ErrorResponse(BaseModel):
    error: str
    detail: str
    code: int
