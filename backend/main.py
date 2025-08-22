"""
AstraLearn AI - FastAPI Backend
Main application entry point for the AI-powered learning management system.
"""

import os
import sys
from contextlib import asynccontextmanager
from typing import Dict, Any

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import structlog
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Import application modules
from app.core.config import settings
from app.core.database import init_db, close_db
from app.core.logging import setup_logging
from app.api.v1.api import api_router
from app.core.middleware import RequestLoggingMiddleware, SecurityHeadersMiddleware

# Setup structured logging
setup_logging()
logger = structlog.get_logger()

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager for startup and shutdown events.
    """
    # Startup
    logger.info("Starting AstraLearn AI backend...")
    
    # Initialize database connection
    await init_db()
    logger.info("Database connection established")
    
    # TODO: Initialize Redis connection
    # TODO: Initialize AI model connections
    # TODO: Initialize file storage connections
    
    logger.info("AstraLearn AI backend started successfully")
    
    yield
    
    # Shutdown
    logger.info("Shutting down AstraLearn AI backend...")
    
    # Close database connection
    await close_db()
    logger.info("Database connection closed")
    
    # TODO: Close Redis connection
    # TODO: Close AI model connections
    # TODO: Close file storage connections
    
    logger.info("AstraLearn AI backend shutdown complete")


# Create FastAPI application instance
app = FastAPI(
    title="AstraLearn AI API",
    description="""
    AstraLearn AI - Self Optimizing Learning Management System
    
    An AI-powered LMS that personalizes pathways, automates grading & feedback, 
    and turns every interaction into actionable insight.
    
    ## Features
    
    * **Adaptive Pathways**: Auto-generated, mastery-based sequences
    * **AI Co-Instructor**: Generates lessons, quizzes, rubrics, and feedback
    * **Real-time Learning Graph**: Tracks prerequisite mastery and concept drift
    * **Enterprise Ready**: SSO, SCIM, FERPA/GDPR controls, audit trails
    * **Human-in-the-Loop**: Approval queues, rubric overrides, explainable suggestions
    
    ## Authentication
    
    This API uses JWT tokens for authentication. Include the token in the Authorization header:
    `Authorization: Bearer <your-token>`
    """,
    version="1.0.0",
    contact={
        "name": "AstraLearn AI Support",
        "email": "support@astralearn.ai",
        "url": "https://astralearn.ai/support",
    },
    license_info={
        "name": "Proprietary",
        "url": "https://astralearn.ai/license",
    },
    docs_url="/docs" if settings.ENVIRONMENT != "production" else None,
    redoc_url="/redoc" if settings.ENVIRONMENT != "production" else None,
    openapi_url="/openapi.json" if settings.ENVIRONMENT != "production" else None,
    lifespan=lifespan,
)

# Add rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=[
        "Accept",
        "Accept-Language",
        "Content-Language",
        "Content-Type",
        "Authorization",
        "X-Requested-With",
        "X-Client-Version",
        "X-API-Key",
    ],
    expose_headers=["X-Total-Count", "X-Page-Count"],
)

# Add trusted host middleware for security
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS if settings.ENVIRONMENT == "production" else ["*"]
)

# Add custom middleware
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(SecurityHeadersMiddleware)

# Include API router
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root() -> Dict[str, Any]:
    """
    Root endpoint providing basic API information.
    """
    return {
        "message": "Welcome to AstraLearn AI API",
        "version": "1.0.0",
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
        "docs_url": "/docs" if settings.ENVIRONMENT != "production" else None,
    }


@app.get("/health")
async def health_check() -> Dict[str, Any]:
    """
    Health check endpoint for monitoring and load balancers.
    """
    # TODO: Add database health check
    # TODO: Add Redis health check
    # TODO: Add AI service health check
    
    return {
        "status": "healthy",
        "timestamp": "2024-01-01T00:00:00Z",  # TODO: Use actual timestamp
        "version": "1.0.0",
        "environment": settings.ENVIRONMENT,
        "services": {
            "database": "healthy",  # TODO: Check actual status
            "redis": "healthy",     # TODO: Check actual status
            "ai_services": "healthy", # TODO: Check actual status
        }
    }


@app.get("/metrics")
async def metrics() -> Dict[str, Any]:
    """
    Metrics endpoint for monitoring and observability.
    """
    # TODO: Implement actual metrics collection
    return {
        "requests_total": 0,
        "requests_per_second": 0.0,
        "error_rate": 0.0,
        "response_time_p95": 0.0,
        "active_connections": 0,
    }


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """
    Global HTTP exception handler.
    """
    logger.error(
        "HTTP exception occurred",
        status_code=exc.status_code,
        detail=exc.detail,
        path=request.url.path,
        method=request.method,
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "type": "http_error",
                "code": exc.status_code,
                "message": exc.detail,
                "path": request.url.path,
            }
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """
    Global validation exception handler.
    """
    logger.error(
        "Validation error occurred",
        errors=exc.errors(),
        path=request.url.path,
        method=request.method,
    )
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": {
                "type": "validation_error",
                "code": 422,
                "message": "Validation error",
                "details": exc.errors(),
                "path": request.url.path,
            }
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Global general exception handler.
    """
    logger.error(
        "Unexpected error occurred",
        error=str(exc),
        error_type=type(exc).__name__,
        path=request.url.path,
        method=request.method,
        exc_info=True,
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "type": "internal_error",
                "code": 500,
                "message": "Internal server error",
                "path": request.url.path,
            }
        },
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.ENVIRONMENT == "development",
        log_level=settings.LOG_LEVEL.lower(),
        access_log=True,
    )
