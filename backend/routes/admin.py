from fastapi import APIRouter, HTTPException, status
from models.website import WebsiteCreate, WebsiteUpdate
from models.moderation import ModerationRuleCreate, ModerationRuleUpdate
from models.user import UserCreate, UserUpdate
from utils.database import db
from datetime import datetime

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/websites")
async def create_website(website_data: WebsiteCreate):
    website_id = db.create_website({
        'name': website_data.name,
        'domain': str(website_data.domain),
        'owner_email': website_data.owner_email,
        'total_comments': 0,
        'blocked_comments': 0,
        'approved_comments': 0
    })
    
    website = db.get_website(website_id)
    return {"website": website, "api_key": website['api_key']}

@router.get("/websites/{website_id}")
async def get_website(website_id: str):
    website = db.get_website(website_id)
    if not website:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Website not found"
        )
    return {"website": website}

@router.put("/websites/{website_id}")
async def update_website(website_id: str, update_data: WebsiteUpdate):
    success = db.update_website(website_id, update_data.dict(exclude_unset=True))
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Website not found"
        )
    return {"message": "Website updated successfully"}

@router.post("/moderation-rules")
async def create_moderation_rule(rule_data: ModerationRuleCreate):
    rule_id = db.create_moderation_rule(rule_data.dict())
    rule = db.get_moderation_rule(rule_id)
    return {"rule": rule}

@router.get("/moderation-rules/{website_id}")
async def get_moderation_rule(website_id: str):
    rule = db.get_moderation_rule_by_website(website_id)
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Moderation rule not found"
        )
    return {"rule": rule}

@router.put("/moderation-rules/{rule_id}")
async def update_moderation_rule(rule_id: str, update_data: ModerationRuleUpdate):
    success = db.update_moderation_rule(rule_id, update_data.dict(exclude_unset=True))
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Moderation rule not found"
        )
    return {"message": "Moderation rule updated successfully"}

@router.post("/users")
async def create_user(user_data: UserCreate):
    user_id = db.create_user({
        'email': user_data.email,
        'username': user_data.username,
        'comment_count': 0,
        'flagged_count': 0
    })
    
    user = db.get_user(user_id)
    return {"user": user}

@router.get("/users/{user_id}")
async def get_user(user_id: str):
    user = db.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return {"user": user}

@router.put("/users/{user_id}")
async def update_user(user_id: str, update_data: UserUpdate):
    success = db.update_user(user_id, update_data.dict(exclude_unset=True))
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return {"message": "User updated successfully"}
