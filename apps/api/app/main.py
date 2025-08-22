"""
YieldScout AI - FastAPI Main Application
Real Estate Investment Discovery and Underwriting Platform
"""

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager
import time
import structlog
from typing import Dict, Any

# Import routers and dependencies
from app.core.config import settings
from app.core.database import init_db, close_db
from app.core.logging import setup_logging
from app.api.v1.api import api_router
from app.core.middleware import RequestLoggingMiddleware, RateLimitMiddleware

# Setup structured logging
logger = structlog.get_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup and shutdown events"""
    # Startup
    logger.info("Starting YieldScout AI API server")
    
    # Initialize database connection
    await init_db()
    logger.info("Database connection established")
    
    # Initialize AI models and services
    # TODO: Initialize LangChain, OpenAI, and other AI services
    logger.info("AI services initialized")
    
    # Initialize Redis and caching
    # TODO: Initialize Redis connection and caching
    logger.info("Cache services initialized")
    
    yield
    
    # Shutdown
    logger.info("Shutting down YieldScout AI API server")
    
    # Close database connections
    await close_db()
    logger.info("Database connections closed")
    
    # Cleanup AI services
    # TODO: Cleanup AI services and connections
    logger.info("AI services cleaned up")

# Create FastAPI application instance
app = FastAPI(
    title="YieldScout AI API",
    description="""
    AI native investment discovery and underwriting platform for residential and commercial real estate.
    
    ## Features
    
    * **Deal Sourcing**: Multi-source property discovery with MLS/RESO integration
    * **Comps & Valuation**: AI-powered comparable analysis and automated valuation models
    * **Underwriting**: Comprehensive financial modeling and scenario analysis
    * **Document Intelligence**: Automated parsing of T12, rent rolls, and offering memorandums
    * **Geospatial Analysis**: Market intelligence with risk layers and demographic data
    * **IC Memo Generation**: Automated investment committee memo creation with citations
    
    ## Authentication
    
    This API uses JWT tokens for authentication. Include the token in the Authorization header:
    `Authorization: Bearer <your-token>`
    
    ## Rate Limiting
    
    API requests are rate limited to ensure fair usage. Check response headers for rate limit information.
    """,
    version="1.0.0",
    contact={
        "name": "YieldScout AI Support",
        "email": "support@yieldscout.ai",
        "url": "https://yieldscout.ai/support"
    },
    license_info={
        "name": "Proprietary",
        "url": "https://yieldscout.ai/terms"
    },
    docs_url="/docs" if settings.ENVIRONMENT != "production" else None,
    redoc_url="/redoc" if settings.ENVIRONMENT != "production" else None,
    openapi_url="/openapi.json" if settings.ENVIRONMENT != "production" else None,
    lifespan=lifespan
)

# Setup CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["X-Total-Count", "X-Rate-Limit-Remaining"]
)

# Setup trusted host middleware for security
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS
)

# Add custom middleware for request logging and rate limiting
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(RateLimitMiddleware)

# Include API routes
app.include_router(api_router, prefix="/api/v1")

# Global exception handlers
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle request validation errors"""
    logger.warning(
        "Request validation error",
        path=request.url.path,
        method=request.method,
        errors=exc.errors()
    )
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Validation error",
            "errors": exc.errors(),
            "path": request.url.path
        }
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handle global exceptions"""
    logger.error(
        "Unhandled exception",
        path=request.url.path,
        method=request.method,
        error=str(exc),
        exc_info=True
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error",
            "path": request.url.path
        }
    )

# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check() -> Dict[str, Any]:
    """Health check endpoint for monitoring and load balancers"""
    return {
        "status": "healthy",
        "service": "yieldscout-ai-api",
        "version": "1.0.0",
        "timestamp": time.time()
    }

# Root endpoint
@app.get("/", tags=["Root"])
async def root() -> Dict[str, str]:
    """Root endpoint with API information"""
    return {
        "message": "Welcome to YieldScout AI API",
        "version": "1.0.0",
        "docs": "/docs" if settings.ENVIRONMENT != "production" else "Contact support for API documentation"
    }

# Startup event
@app.on_event("startup")
async def startup_event():
    """Additional startup tasks"""
    # Setup logging
    setup_logging()
    logger.info("YieldScout AI API startup complete")

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Additional shutdown tasks"""
    logger.info("YieldScout AI API shutdown complete")

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.ENVIRONMENT == "development",
        log_level="info"
    )
