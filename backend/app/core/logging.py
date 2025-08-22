"""
Logging configuration for AstraLearn AI backend.
Uses structlog for structured logging with JSON output.
"""

import sys
import logging
from typing import Any, Dict
import structlog
from structlog.stdlib import LoggerFactory
from structlog.processors import (
    TimeStamper,
    JSONRenderer,
    format_exc_info,
    add_log_level,
    add_logger_name,
)

from app.core.config import settings


def setup_logging() -> None:
    """
    Configure structured logging for the application.
    """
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
            TimeStamper(fmt="iso"),
            
            # Add log level and logger name
            add_log_level,
            add_logger_name,
            
            # Add exception info if present
            format_exc_info,
            
            # Render as JSON
            JSONRenderer() if settings.is_production else structlog.dev.ConsoleRenderer(),
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        logger_factory=LoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str = None) -> structlog.BoundLogger:
    """
    Get a structured logger instance.
    
    Args:
        name: Logger name (optional)
        
    Returns:
        Configured structlog logger
    """
    return structlog.get_logger(name)


# Custom log processors
def add_request_id(logger: structlog.BoundLogger, method_name: str, event_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Add request ID to log entries if available.
    """
    # TODO: Extract request ID from context
    # request_id = getattr(context, 'request_id', None)
    # if request_id:
    #     event_dict['request_id'] = request_id
    return event_dict


def add_user_info(logger: structlog.BoundLogger, method_name: str, event_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Add user information to log entries if available.
    """
    # TODO: Extract user info from context
    # user_id = getattr(context, 'user_id', None)
    # if user_id:
    #     event_dict['user_id'] = user_id
    return event_dict


def add_tenant_info(logger: structlog.BoundLogger, method_name: str, event_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Add tenant information to log entries if available.
    """
    # TODO: Extract tenant info from context
    # tenant_id = getattr(context, 'tenant_id', None)
    # if tenant_id:
    #     event_dict['tenant_id'] = tenant_id
    return event_dict


# Logging utilities
class LogContext:
    """
    Context manager for adding contextual information to logs.
    """
    
    def __init__(self, **kwargs):
        self.context = kwargs
        self.old_context = {}
    
    def __enter__(self):
        # Store old context and set new context
        # TODO: Implement context management
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Restore old context
        # TODO: Implement context restoration
        pass


def log_request(request_id: str, method: str, path: str, user_id: str = None, tenant_id: str = None):
    """
    Log HTTP request information.
    """
    logger = get_logger("http.request")
    logger.info(
        "HTTP request",
        request_id=request_id,
        method=method,
        path=path,
        user_id=user_id,
        tenant_id=tenant_id,
    )


def log_response(request_id: str, status_code: int, response_time: float):
    """
    Log HTTP response information.
    """
    logger = get_logger("http.response")
    logger.info(
        "HTTP response",
        request_id=request_id,
        status_code=status_code,
        response_time=response_time,
    )


def log_database_query(sql: str, params: dict = None, execution_time: float = None):
    """
    Log database query information.
    """
    logger = get_logger("database.query")
    logger.debug(
        "Database query",
        sql=sql,
        params=params,
        execution_time=execution_time,
    )


def log_ai_request(model: str, prompt: str, response_time: float = None, tokens_used: int = None):
    """
    Log AI model request information.
    """
    logger = get_logger("ai.request")
    logger.info(
        "AI model request",
        model=model,
        prompt_length=len(prompt),
        response_time=response_time,
        tokens_used=tokens_used,
    )


def log_security_event(event_type: str, user_id: str = None, ip_address: str = None, details: dict = None):
    """
    Log security-related events.
    """
    logger = get_logger("security.event")
    logger.warning(
        "Security event",
        event_type=event_type,
        user_id=user_id,
        ip_address=ip_address,
        details=details,
    )


def log_performance_metric(metric_name: str, value: float, unit: str = None, tags: dict = None):
    """
    Log performance metrics.
    """
    logger = get_logger("performance.metric")
    logger.info(
        "Performance metric",
        metric_name=metric_name,
        value=value,
        unit=unit,
        tags=tags,
    )


# Export logging utilities
__all__ = [
    "setup_logging",
    "get_logger",
    "LogContext",
    "log_request",
    "log_response",
    "log_database_query",
    "log_ai_request",
    "log_security_event",
    "log_performance_metric",
]
