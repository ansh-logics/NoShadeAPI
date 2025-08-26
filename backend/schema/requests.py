from pydantic import BaseModel
from typing import Optional

class CommentSubmissionRequest(BaseModel):
    content: str
    user_id: str
    website_id: str

class ModerationDecisionRequest(BaseModel):
    comment_id: str
    action: str
    moderator_id: str

class UserBlockRequest(BaseModel):
    user_id: str
    duration_hours: Optional[int] = None
    reason: str

class BulkModerationRequest(BaseModel):
    comment_ids: list[str]
    action: str
    moderator_id: str
