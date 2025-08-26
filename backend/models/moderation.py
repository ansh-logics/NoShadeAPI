from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum

class ModerationAction(str, Enum):
    AUTO_APPROVE = "auto_approve"
    AUTO_REJECT = "auto_reject"
    REQUIRE_REVIEW = "require_review"
    BLOCK_USER = "block_user"

class ModerationRule(BaseModel):
    id: Optional[str] = None
    website_id: str
    toxicity_threshold: float = 0.7
    auto_block_enabled: bool = True
    auto_approve_threshold: float = 0.3
    blocked_categories: list[str] = []
    action_for_high_toxicity: ModerationAction = ModerationAction.AUTO_REJECT
    action_for_medium_toxicity: ModerationAction = ModerationAction.REQUIRE_REVIEW
    action_for_low_toxicity: ModerationAction = ModerationAction.AUTO_APPROVE
    created_at: datetime
    updated_at: Optional[datetime] = None

class ModerationResult(BaseModel):
    comment_id: str
    action_taken: ModerationAction
    confidence_score: float
    reasoning: str
    flagged_categories: list[str]
    processed_at: datetime

class ModerationRuleCreate(BaseModel):
    website_id: str
    toxicity_threshold: Optional[float] = 0.7
    auto_block_enabled: Optional[bool] = True
    auto_approve_threshold: Optional[float] = 0.3
    blocked_categories: Optional[list[str]] = []
    action_for_high_toxicity: Optional[ModerationAction] = ModerationAction.AUTO_REJECT
    action_for_medium_toxicity: Optional[ModerationAction] = ModerationAction.REQUIRE_REVIEW
    action_for_low_toxicity: Optional[ModerationAction] = ModerationAction.AUTO_APPROVE

class ModerationRuleUpdate(BaseModel):
    toxicity_threshold: Optional[float] = None
    auto_block_enabled: Optional[bool] = None
    auto_approve_threshold: Optional[float] = None
    blocked_categories: Optional[list[str]] = None
    action_for_high_toxicity: Optional[ModerationAction] = None
    action_for_medium_toxicity: Optional[ModerationAction] = None
    action_for_low_toxicity: Optional[ModerationAction] = None
