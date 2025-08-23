"""
YieldScout AI - Main API Router
Combines all API endpoint routers into a single application
"""

from fastapi import APIRouter

# Import actual routers
from app.api.v1.properties import router as properties_router
from app.api.v1.underwriting import router as underwriting_router
from app.api.v1.comps import router as comps_router
from app.api.v1.documents import router as documents_router
from app.api.v1.memos import router as memos_router

# TODO: Import additional routers when they're created
# from app.api.v1 import auth, pipeline, alerts

# Create main API router
api_router = APIRouter()

# Include actual routers
api_router.include_router(properties_router, prefix="/properties", tags=["Properties"])
api_router.include_router(underwriting_router, prefix="/underwriting", tags=["Underwriting"])
api_router.include_router(comps_router, prefix="/comps", tags=["Comparables"])
api_router.include_router(documents_router, prefix="/documents", tags=["Documents"])
api_router.include_router(memos_router, prefix="/memos", tags=["Memos"])

# TODO: Include additional routers when they're created
# api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# api_router.include_router(pipeline.router, prefix="/pipeline", tags=["Pipeline"])
# api_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])

# Placeholder health check endpoint
@api_router.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint for API monitoring"""
    return {
        "status": "healthy",
        "service": "yieldscout-ai-api",
        "version": "1.0.0"
    }
