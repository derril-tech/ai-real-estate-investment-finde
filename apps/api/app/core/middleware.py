"""
YieldScout AI - Custom Middleware
Request logging, rate limiting, and other middleware components
"""

import time
import uuid
from typing import Callable
from fastapi import Request, Response
from fastapi.middleware.base import BaseHTTPMiddleware
from starlette.middleware.base import RequestResponseEndpoint
import structlog

from app.core.config import settings
from app.core.logging import log_request, log_response

logger = structlog.get_logger()

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Middleware for logging HTTP requests and responses"""
    
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Generate unique request ID
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id
        
        # Log request start
        start_time = time.time()
        log_request(
            request_id=request_id,
            method=request.method,
            path=str(request.url.path),
            query_params=dict(request.query_params),
            client_ip=request.client.host if request.client else None,
            user_agent=request.headers.get("user-agent"),
        )
        
        try:
            # Process request
            response = await call_next(request)
            
            # Calculate duration
            duration_ms = (time.time() - start_time) * 1000
            
            # Log response
            log_response(
                request_id=request_id,
                status_code=response.status_code,
                duration_ms=duration_ms,
                content_length=response.headers.get("content-length"),
            )
            
            # Add request ID to response headers
            response.headers["X-Request-ID"] = request_id
            
            return response
            
        except Exception as e:
            # Calculate duration
            duration_ms = (time.time() - start_time) * 1000
            
            # Log error
            logger.error(
                "Request failed",
                request_id=request_id,
                method=request.method,
                path=str(request.url.path),
                duration_ms=duration_ms,
                error=str(e),
                exc_info=True
            )
            raise

class RateLimitMiddleware(BaseHTTPMiddleware):
    """Middleware for rate limiting requests"""
    
    def __init__(self, app, rate_limit_per_minute: int = None, rate_limit_per_hour: int = None):
        super().__init__(app)
        self.rate_limit_per_minute = rate_limit_per_minute or settings.RATE_LIMIT_PER_MINUTE
        self.rate_limit_per_hour = rate_limit_per_hour or settings.RATE_LIMIT_PER_HOUR
        self.request_counts = {}  # In production, use Redis for this
    
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Get client identifier (IP address or user ID)
        client_id = self._get_client_id(request)
        
        # Check rate limits
        if not self._check_rate_limit(client_id):
            logger.warning(
                "Rate limit exceeded",
                client_id=client_id,
                method=request.method,
                path=str(request.url.path)
            )
            return Response(
                content="Rate limit exceeded",
                status_code=429,
                headers={"Retry-After": "60"}
            )
        
        # Process request
        response = await call_next(request)
        
        # Add rate limit headers
        response.headers["X-Rate-Limit-Limit"] = str(self.rate_limit_per_minute)
        response.headers["X-Rate-Limit-Remaining"] = str(self._get_remaining_requests(client_id))
        response.headers["X-Rate-Limit-Reset"] = str(int(time.time() + 60))
        
        return response
    
    def _get_client_id(self, request: Request) -> str:
        """Get client identifier for rate limiting"""
        # In production, use user ID if authenticated, otherwise IP
        return request.client.host if request.client else "unknown"
    
    def _check_rate_limit(self, client_id: str) -> bool:
        """Check if client has exceeded rate limits"""
        current_time = time.time()
        
        # Initialize client tracking if not exists
        if client_id not in self.request_counts:
            self.request_counts[client_id] = {
                "minute": {"count": 0, "reset_time": current_time + 60},
                "hour": {"count": 0, "reset_time": current_time + 3600}
            }
        
        client_data = self.request_counts[client_id]
        
        # Reset counters if time has passed
        if current_time > client_data["minute"]["reset_time"]:
            client_data["minute"] = {"count": 0, "reset_time": current_time + 60}
        
        if current_time > client_data["hour"]["reset_time"]:
            client_data["hour"] = {"count": 0, "reset_time": current_time + 3600}
        
        # Check limits
        if client_data["minute"]["count"] >= self.rate_limit_per_minute:
            return False
        
        if client_data["hour"]["count"] >= self.rate_limit_per_hour:
            return False
        
        # Increment counters
        client_data["minute"]["count"] += 1
        client_data["hour"]["count"] += 1
        
        return True
    
    def _get_remaining_requests(self, client_id: str) -> int:
        """Get remaining requests for client"""
        if client_id not in self.request_counts:
            return self.rate_limit_per_minute
        
        client_data = self.request_counts[client_id]
        return max(0, self.rate_limit_per_minute - client_data["minute"]["count"])

class SecurityMiddleware(BaseHTTPMiddleware):
    """Middleware for security headers and basic security checks"""
    
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Process request
        response = await call_next(request)
        
        # Add security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"
        
        # Add CORS headers if needed
        if "origin" in request.headers:
            origin = request.headers["origin"]
            if origin in settings.ALLOWED_ORIGINS:
                response.headers["Access-Control-Allow-Origin"] = origin
                response.headers["Access-Control-Allow-Credentials"] = "true"
        
        return response

class PerformanceMiddleware(BaseHTTPMiddleware):
    """Middleware for performance monitoring"""
    
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Start timing
        start_time = time.time()
        
        # Process request
        response = await call_next(request)
        
        # Calculate duration
        duration_ms = (time.time() - start_time) * 1000
        
        # Log slow requests
        if duration_ms > 1000:  # Log requests taking more than 1 second
            logger.warning(
                "Slow request detected",
                method=request.method,
                path=str(request.url.path),
                duration_ms=duration_ms,
                status_code=response.status_code
            )
        
        # Add performance headers
        response.headers["X-Response-Time"] = f"{duration_ms:.2f}ms"
        
        return response
