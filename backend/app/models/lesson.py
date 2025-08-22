"""
Lesson models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class LessonType(str, Enum):
    """Lesson content types."""
    VIDEO = "video"
    TEXT = "text"
    INTERACTIVE = "interactive"
    QUIZ = "quiz"
    ASSIGNMENT = "assignment"
    DISCUSSION = "discussion"
    RESOURCE = "resource"


class LessonStatus(str, Enum):
    """Lesson status."""
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"
    PRIVATE = "private"


class ContentType(str, Enum):
    """Content types for lesson content."""
    TEXT = "text"
    VIDEO = "video"
    AUDIO = "audio"
    IMAGE = "image"
    PDF = "pdf"
    DOCUMENT = "document"
    PRESENTATION = "presentation"
    SPREADSHEET = "spreadsheet"
    LINK = "link"
    EMBED = "embed"


class Lesson(BaseModel):
    """Lesson model."""
    
    # Basic info
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    slug: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Course relationship
    course_id: Mapped[str] = mapped_column(String(36), ForeignKey("course.id"), nullable=False)
    
    # Lesson details
    lesson_type: Mapped[LessonType] = mapped_column(SQLEnum(LessonType), default=LessonType.VIDEO, nullable=False)
    status: Mapped[LessonStatus] = mapped_column(SQLEnum(LessonStatus), default=LessonStatus.DRAFT, nullable=False)
    
    # Structure
    order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    duration: Mapped[int] = mapped_column(Integer, default=0, nullable=False)  # in minutes
    
    # Content
    content: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    content_summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Media
    thumbnail_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    video_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    audio_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Settings
    is_free: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    requires_completion: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    allow_download: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Prerequisites
    prerequisites: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Learning objectives
    learning_objectives: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Resources
    resources: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Statistics
    view_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completion_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    average_time_spent: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # in seconds
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    course: Mapped["Course"] = relationship("Course", back_populates="lessons")
    contents: Mapped[list["LessonContent"]] = relationship("LessonContent", back_populates="lesson", order_by="LessonContent.order")
    
    def __repr__(self) -> str:
        return f"<Lesson(id={self.id}, title={self.title}, type={self.lesson_type})>"
    
    @property
    def is_published(self) -> bool:
        """Check if lesson is published."""
        return self.status == LessonStatus.PUBLISHED
    
    @property
    def duration_formatted(self) -> str:
        """Get formatted duration."""
        hours = self.duration // 60
        minutes = self.duration % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        else:
            return f"{minutes}m"
    
    @property
    def completion_rate(self) -> float:
        """Get lesson completion rate."""
        if self.view_count == 0:
            return 0.0
        return (self.completion_count / self.view_count) * 100
    
    def increment_view_count(self) -> None:
        """Increment view count."""
        self.view_count += 1
    
    def increment_completion_count(self) -> None:
        """Increment completion count."""
        self.completion_count += 1


class LessonContent(BaseModel):
    """Lesson content model for rich content."""
    
    # Foreign key
    lesson_id: Mapped[str] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=False)
    
    # Content details
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    content_type: Mapped[ContentType] = mapped_column(SQLEnum(ContentType), nullable=False)
    
    # Structure
    order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Content
    content: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    content_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Media
    file_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    file_size: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # in bytes
    file_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    
    # Settings
    is_required: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_downloadable: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Display settings
    display_duration: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # in seconds
    auto_advance: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    lesson: Mapped["Lesson"] = relationship("Lesson", back_populates="contents")
    
    def __repr__(self) -> str:
        return f"<LessonContent(id={self.id}, type={self.content_type}, order={self.order})>"
    
    @property
    def file_size_formatted(self) -> str:
        """Get formatted file size."""
        if not self.file_size:
            return "Unknown"
        
        for unit in ['B', 'KB', 'MB', 'GB']:
            if self.file_size < 1024.0:
                return f"{self.file_size:.1f} {unit}"
            self.file_size /= 1024.0
        return f"{self.file_size:.1f} TB"
    
    @property
    def display_duration_formatted(self) -> str:
        """Get formatted display duration."""
        if not self.display_duration:
            return "Unknown"
        
        minutes = self.display_duration // 60
        seconds = self.display_duration % 60
        
        if minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
