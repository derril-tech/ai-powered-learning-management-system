"""
Course models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Float, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class CourseStatus(str, Enum):
    """Course status."""
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"
    PRIVATE = "private"


class CourseLevel(str, Enum):
    """Course difficulty level."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class EnrollmentStatus(str, Enum):
    """Course enrollment status."""
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    DROPPED = "dropped"
    SUSPENDED = "suspended"


class Course(BaseModel):
    """Course model."""
    
    # Basic info
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    slug: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    short_description: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Course details
    instructor_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    category_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("coursecategory.id"), nullable=True)
    
    # Status and visibility
    status: Mapped[CourseStatus] = mapped_column(SQLEnum(CourseStatus), default=CourseStatus.DRAFT, nullable=False)
    level: Mapped[CourseLevel] = mapped_column(SQLEnum(CourseLevel), default=CourseLevel.BEGINNER, nullable=False)
    is_featured: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_free: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Media
    thumbnail_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    preview_video_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Course structure
    total_lessons: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_duration: Mapped[int] = mapped_column(Integer, default=0, nullable=False)  # in minutes
    total_quizzes: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Pricing
    price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    original_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    currency: Mapped[str] = mapped_column(String(3), default="USD", nullable=False)
    
    # Requirements
    prerequisites: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    learning_objectives: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    target_audience: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # SEO and metadata
    meta_title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    meta_description: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    tags: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Settings
    allow_reviews: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    allow_certificates: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    completion_threshold: Mapped[float] = mapped_column(Float, default=80.0, nullable=False)  # percentage
    
    # Statistics
    enrollment_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completion_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    average_rating: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    review_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    instructor: Mapped["User"] = relationship("User", back_populates="created_courses", foreign_keys=[instructor_id])
    category: Mapped[Optional["CourseCategory"]] = relationship("CourseCategory", back_populates="courses")
    lessons: Mapped[list["Lesson"]] = relationship("Lesson", back_populates="course", order_by="Lesson.order")
    enrollments: Mapped[list["CourseEnrollment"]] = relationship("CourseEnrollment", back_populates="course")
    assessments: Mapped[list["Assessment"]] = relationship("Assessment", back_populates="course")
    
    def __repr__(self) -> str:
        return f"<Course(id={self.id}, title={self.title}, status={self.status})>"
    
    @property
    def is_published(self) -> bool:
        """Check if course is published."""
        return self.status == CourseStatus.PUBLISHED
    
    @property
    def duration_formatted(self) -> str:
        """Get formatted duration."""
        hours = self.total_duration // 60
        minutes = self.total_duration % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        else:
            return f"{minutes}m"
    
    @property
    def completion_rate(self) -> float:
        """Get course completion rate."""
        if self.enrollment_count == 0:
            return 0.0
        return (self.completion_count / self.enrollment_count) * 100
    
    def update_statistics(self) -> None:
        """Update course statistics."""
        # This would be called after lessons/assessments are updated
        pass


class CourseCategory(BaseModel):
    """Course category model."""
    
    # Basic info
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Hierarchy
    parent_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("coursecategory.id"), nullable=True)
    
    # Media
    icon_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    banner_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Settings
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Statistics
    course_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Relationships
    parent: Mapped[Optional["CourseCategory"]] = relationship("CourseCategory", remote_side="CourseCategory.id")
    children: Mapped[list["CourseCategory"]] = relationship("CourseCategory", back_populates="parent")
    courses: Mapped[list["Course"]] = relationship("Course", back_populates="category")
    
    def __repr__(self) -> str:
        return f"<CourseCategory(id={self.id}, name={self.name})>"


class CourseEnrollment(BaseModel):
    """Course enrollment model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    course_id: Mapped[str] = mapped_column(String(36), ForeignKey("course.id"), nullable=False)
    
    # Enrollment details
    status: Mapped[EnrollmentStatus] = mapped_column(SQLEnum(EnrollmentStatus), default=EnrollmentStatus.ACTIVE, nullable=False)
    enrolled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Progress tracking
    progress_percentage: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    lessons_completed: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_lessons: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Assessment tracking
    assessments_passed: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_assessments: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Certificate
    certificate_issued: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    certificate_issued_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    certificate_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="enrollments")
    course: Mapped["Course"] = relationship("Course", back_populates="enrollments")
    progress: Mapped[list["CourseProgress"]] = relationship("CourseProgress", back_populates="enrollment")
    
    def __repr__(self) -> str:
        return f"<CourseEnrollment(user_id={self.user_id}, course_id={self.course_id}, status={self.status})>"
    
    @property
    def is_completed(self) -> bool:
        """Check if enrollment is completed."""
        return self.status == EnrollmentStatus.COMPLETED
    
    @property
    def is_active(self) -> bool:
        """Check if enrollment is active."""
        return self.status == EnrollmentStatus.ACTIVE
    
    def mark_completed(self) -> None:
        """Mark enrollment as completed."""
        self.status = EnrollmentStatus.COMPLETED
        self.completed_at = datetime.utcnow()
        self.progress_percentage = 100.0


class CourseProgress(BaseModel):
    """Course progress tracking model."""
    
    # Foreign keys
    enrollment_id: Mapped[str] = mapped_column(String(36), ForeignKey("courseenrollment.id"), nullable=False)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Progress details
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Time tracking
    time_spent: Mapped[int] = mapped_column(Integer, default=0, nullable=False)  # in seconds
    last_accessed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Completion status
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    completion_percentage: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Assessment results
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    passed: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    enrollment: Mapped["CourseEnrollment"] = relationship("CourseEnrollment", back_populates="progress")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    
    def __repr__(self) -> str:
        return f"<CourseProgress(enrollment_id={self.enrollment_id}, is_completed={self.is_completed})>"
    
    def mark_completed(self, score: Optional[float] = None) -> None:
        """Mark progress as completed."""
        self.is_completed = True
        self.completed_at = datetime.utcnow()
        self.completion_percentage = 100.0
        
        if score is not None:
            self.score = score
            self.passed = score >= 80.0  # Assuming 80% is passing
    
    def update_time_spent(self, seconds: int) -> None:
        """Update time spent on this item."""
        self.time_spent += seconds
        self.last_accessed_at = datetime.utcnow()
