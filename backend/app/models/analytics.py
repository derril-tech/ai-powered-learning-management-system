"""
Analytics models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Float, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class ActivityType(str, Enum):
    """User activity types."""
    LOGIN = "login"
    LOGOUT = "logout"
    COURSE_VIEW = "course_view"
    LESSON_VIEW = "lesson_view"
    LESSON_COMPLETE = "lesson_complete"
    ASSESSMENT_START = "assessment_start"
    ASSESSMENT_COMPLETE = "assessment_complete"
    ASSESSMENT_SUBMIT = "assessment_submit"
    COURSE_ENROLL = "course_enroll"
    COURSE_COMPLETE = "course_complete"
    SEARCH = "search"
    DOWNLOAD = "download"
    AI_INTERACTION = "ai_interaction"
    FEEDBACK_SUBMIT = "feedback_submit"


class SessionStatus(str, Enum):
    """Session status."""
    ACTIVE = "active"
    EXPIRED = "expired"
    TERMINATED = "terminated"


class LearningPathStatus(str, Enum):
    """Learning path status."""
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    PAUSED = "paused"


class UserActivity(BaseModel):
    """User activity tracking model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    
    # Activity details
    activity_type: Mapped[ActivityType] = mapped_column(SQLEnum(ActivityType), nullable=False)
    session_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Context
    course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Timing
    activity_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    duration: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # in seconds
    
    # Data
    data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Device info
    user_agent: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    device_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="activities")
    course: Mapped[Optional["Course"]] = relationship("Course")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    
    def __repr__(self) -> str:
        return f"<UserActivity(id={self.id}, type={self.activity_type}, user_id={self.user_id})>"


class CourseAnalytics(BaseModel):
    """Course analytics model."""
    
    # Foreign key
    course_id: Mapped[str] = mapped_column(String(36), ForeignKey("course.id"), nullable=False)
    
    # Enrollment analytics
    total_enrollments: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    active_enrollments: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completed_enrollments: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    dropped_enrollments: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Engagement analytics
    total_views: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    unique_viewers: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    average_time_spent: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # in minutes
    completion_rate: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # percentage
    
    # Assessment analytics
    total_assessments: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    average_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pass_rate: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # percentage
    
    # Revenue analytics (if applicable)
    total_revenue: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    average_rating: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    review_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Time-based analytics
    daily_active_users: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    weekly_active_users: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    monthly_active_users: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Additional data
    analytics_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    course: Mapped["Course"] = relationship("Course")
    
    def __repr__(self) -> str:
        return f"<CourseAnalytics(course_id={self.course_id}, enrollments={self.total_enrollments})>"
    
    @property
    def enrollment_rate(self) -> float:
        """Get enrollment rate."""
        if self.total_views == 0:
            return 0.0
        return (self.total_enrollments / self.total_views) * 100
    
    @property
    def retention_rate(self) -> float:
        """Get retention rate."""
        if self.total_enrollments == 0:
            return 0.0
        return (self.active_enrollments / self.total_enrollments) * 100
    
    def update_analytics(self) -> None:
        """Update course analytics."""
        # This would be called periodically or after significant events
        pass


class LearningPath(BaseModel):
    """Learning path model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    
    # Path details
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[LearningPathStatus] = mapped_column(SQLEnum(LearningPathStatus), default=LearningPathStatus.DRAFT, nullable=False)
    
    # Structure
    total_courses: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completed_courses: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_duration: Mapped[int] = mapped_column(Integer, default=0, nullable=False)  # in minutes
    
    # Progress
    progress_percentage: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    current_course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    current_lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    
    # Goals
    target_completion_date: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    estimated_completion_date: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Settings
    is_public: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    allow_recommendations: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Additional data
    path_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)  # Course sequence and dependencies
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User")
    current_course: Mapped[Optional["Course"]] = relationship("Course", foreign_keys=[current_course_id])
    current_lesson: Mapped[Optional["Lesson"]] = relationship("Lesson", foreign_keys=[current_lesson_id])
    
    def __repr__(self) -> str:
        return f"<LearningPath(id={self.id}, title={self.title}, user_id={self.user_id})>"
    
    @property
    def is_completed(self) -> bool:
        """Check if learning path is completed."""
        return self.status == LearningPathStatus.COMPLETED
    
    @property
    def is_active(self) -> bool:
        """Check if learning path is active."""
        return self.status == LearningPathStatus.ACTIVE
    
    @property
    def time_remaining(self) -> Optional[int]:
        """Get estimated time remaining in minutes."""
        if self.progress_percentage == 0:
            return self.total_duration
        
        if self.progress_percentage >= 100:
            return 0
        
        completed_time = (self.progress_percentage / 100) * self.total_duration
        return int(self.total_duration - completed_time)
    
    def update_progress(self) -> None:
        """Update learning path progress."""
        if self.total_courses > 0:
            self.progress_percentage = (self.completed_courses / self.total_courses) * 100
            
            if self.progress_percentage >= 100:
                self.status = LearningPathStatus.COMPLETED
