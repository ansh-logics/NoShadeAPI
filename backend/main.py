from fastapi import FastAPI
from routes.moderation import router as moderation_router
from routes.dashboard import router as dashboard_router
from routes.admin import router as admin_router
from middleware.cors import add_cors_middleware
from middleware.rate_limit import RateLimitMiddleware

app = FastAPI(
    title="NoShadeAPI",
    description="AI-powered content moderation API for websites",
    version="1.0.0"
)

add_cors_middleware(app)
app.add_middleware(RateLimitMiddleware, calls=100, period=60)

app.include_router(moderation_router, prefix="/api")
app.include_router(dashboard_router, prefix="/api")
app.include_router(admin_router, prefix="/api")

@app.get("/")
async def root():
    return {
        "message": "NoShadeAPI - Content Moderation Service",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "NoShadeAPI"}
