from fastapi import APIRouter, Depends, Query
from schema.responses import DashboardStatsResponse
from controller.dashboard_controller import DashboardController
from utils.auth import get_current_website

router = APIRouter(prefix="/dashboard", tags=["dashboard"])
dashboard_controller = DashboardController()

@router.get("/stats", response_model=DashboardStatsResponse)
async def get_dashboard_stats(website = Depends(get_current_website)):
    stats = dashboard_controller.get_website_stats(website['id'])
    return DashboardStatsResponse(**stats)

@router.get("/comments/recent")
async def get_recent_comments(
    limit: int = Query(20, ge=1, le=100),
    website = Depends(get_current_website)
):
    comments = dashboard_controller.get_recent_comments(website['id'], limit)
    return {"comments": comments}

@router.get("/users/flagged")
async def get_flagged_users(website = Depends(get_current_website)):
    users = dashboard_controller.get_flagged_users(website['id'])
    return {"flagged_users": users}

@router.get("/analytics")
async def get_moderation_analytics(
    days: int = Query(7, ge=1, le=90),
    website = Depends(get_current_website)
):
    analytics = dashboard_controller.get_moderation_analytics(website['id'], days)
    return analytics
