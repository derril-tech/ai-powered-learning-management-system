"""
Main API router for AstraLearn AI v1.
Combines all endpoint routers into a single API.
"""

from fastapi import APIRouter

# TODO: Import all endpoint routers
# from app.api.v1.endpoints import auth, courses, lessons, assessments, ai, analytics, files, users

# Create main API router
api_router = APIRouter()

# TODO: Include all endpoint routers
# api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# api_router.include_router(courses.router, prefix="/courses", tags=["Courses"])
# api_router.include_router(lessons.router, prefix="/lessons", tags=["Lessons"])
# api_router.include_router(assessments.router, prefix="/assessments", tags=["Assessments"])
# api_router.include_router(ai.router, prefix="/ai", tags=["AI Features"])
# api_router.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
# api_router.include_router(files.router, prefix="/files", tags=["File Management"])
# api_router.include_router(users.router, prefix="/users", tags=["User Management"])

# Health check endpoint
@api_router.get("/health")
async def health_check():
    """
    Health check endpoint for the API.
    """
    return {
        "status": "healthy",
        "version": "1.0.0",
        "message": "AstraLearn AI API is running"
    }
