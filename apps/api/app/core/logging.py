"""
YieldScout AI - Logging Configuration
Structured logging setup with different output formats and levels
"""

import sys
import structlog
from typing import Any, Dict
import logging

from app.core.config import settings

def setup_logging():
    """Setup structured logging configuration"""
    
    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, settings.LOG_LEVEL),
    )
    
    # Configure structlog
    structlog.configure(
        processors=[
            # Add timestamp
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            
            # Format output based on environment
            structlog.processors.JSONRenderer() if settings.LOG_FORMAT == "json" 
            else structlog.dev.ConsoleRenderer(colors=True),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    # Set log levels for external libraries
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    logging.getLogger("uvicorn.access").setLevel(logging.INFO)
    logging.getLogger("sqlalchemy.engine").setLevel(
        logging.DEBUG if settings.DEBUG else logging.WARNING
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("openai").setLevel(logging.WARNING)
    logging.getLogger("anthropic").setLevel(logging.WARNING)

def get_logger(name: str = None) -> structlog.BoundLogger:
    """Get a structured logger instance"""
    return structlog.get_logger(name)

# Logging utilities
def log_request(request_id: str, method: str, path: str, **kwargs):
    """Log HTTP request details"""
    logger = get_logger("http.request")
    logger.info(
        "HTTP request",
        request_id=request_id,
        method=method,
        path=path,
        **kwargs
    )

def log_response(request_id: str, status_code: int, duration_ms: float, **kwargs):
    """Log HTTP response details"""
    logger = get_logger("http.response")
    logger.info(
        "HTTP response",
        request_id=request_id,
        status_code=status_code,
        duration_ms=duration_ms,
        **kwargs
    )

def log_error(error: Exception, context: Dict[str, Any] = None):
    """Log error with context"""
    logger = get_logger("error")
    logger.error(
        "Application error",
        error_type=type(error).__name__,
        error_message=str(error),
        context=context or {},
        exc_info=True
    )

def log_performance(operation: str, duration_ms: float, **kwargs):
    """Log performance metrics"""
    logger = get_logger("performance")
    logger.info(
        "Performance metric",
        operation=operation,
        duration_ms=duration_ms,
        **kwargs
    )

def log_security(event: str, user_id: str = None, **kwargs):
    """Log security events"""
    logger = get_logger("security")
    logger.warning(
        "Security event",
        event=event,
        user_id=user_id,
        **kwargs
    )

def log_ai_request(model: str, operation: str, tokens_used: int = None, **kwargs):
    """Log AI model requests"""
    logger = get_logger("ai.request")
    logger.info(
        "AI model request",
        model=model,
        operation=operation,
        tokens_used=tokens_used,
        **kwargs
    )

def log_database_operation(operation: str, table: str, duration_ms: float, **kwargs):
    """Log database operations"""
    logger = get_logger("database")
    logger.info(
        "Database operation",
        operation=operation,
        table=table,
        duration_ms=duration_ms,
        **kwargs
    )
