"""
File models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Integer, String, Text, Float
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class FileType(str, Enum):
    """File types."""
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    DOCUMENT = "document"
    PRESENTATION = "presentation"
    SPREADSHEET = "spreadsheet"
    PDF = "pdf"
    ARCHIVE = "archive"
    CODE = "code"
    OTHER = "other"


class FileStatus(str, Enum):
    """File status."""
    UPLOADING = "uploading"
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"
    DELETED = "deleted"


class File(BaseModel):
    """File model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    
    # File details
    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    file_type: Mapped[FileType] = mapped_column(SQLEnum(FileType), nullable=False)
    mime_type: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Storage
    file_path: Mapped[str] = mapped_column(String(500), nullable=False)
    file_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    storage_provider: Mapped[str] = mapped_column(String(50), default="local", nullable=False)
    bucket_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # File properties
    file_size: Mapped[int] = mapped_column(Integer, nullable=False)  # in bytes
    checksum: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    
    # Status and processing
    status: Mapped[FileStatus] = mapped_column(SQLEnum(FileStatus), default=FileStatus.UPLOADING, nullable=False)
    processing_progress: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)  # percentage
    processing_error: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Context
    course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Access control
    is_public: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_downloadable: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    access_token: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Usage tracking
    download_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    view_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_accessed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Metadata
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    tags: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User")
    course: Mapped[Optional["Course"]] = relationship("Course")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    
    def __repr__(self) -> str:
        return f"<File(id={self.id}, filename={self.filename}, type={self.file_type})>"
    
    @property
    def file_size_formatted(self) -> str:
        """Get formatted file size."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if self.file_size < 1024.0:
                return f"{self.file_size:.1f} {unit}"
            self.file_size /= 1024.0
        return f"{self.file_size:.1f} TB"
    
    @property
    def is_ready(self) -> bool:
        """Check if file is ready for use."""
        return self.status == FileStatus.READY
    
    @property
    def is_image(self) -> bool:
        """Check if file is an image."""
        return self.file_type == FileType.IMAGE
    
    @property
    def is_video(self) -> bool:
        """Check if file is a video."""
        return self.file_type == FileType.VIDEO
    
    @property
    def is_audio(self) -> bool:
        """Check if file is an audio file."""
        return self.file_type == FileType.AUDIO
    
    @property
    def is_document(self) -> bool:
        """Check if file is a document."""
        return self.file_type in [FileType.DOCUMENT, FileType.PDF, FileType.PRESENTATION, FileType.SPREADSHEET]
    
    def increment_download_count(self) -> None:
        """Increment download count."""
        self.download_count += 1
        self.last_accessed_at = datetime.utcnow()
    
    def increment_view_count(self) -> None:
        """Increment view count."""
        self.view_count += 1
        self.last_accessed_at = datetime.utcnow()
    
    def mark_as_ready(self) -> None:
        """Mark file as ready."""
        self.status = FileStatus.READY
        self.processing_progress = 100.0
    
    def mark_as_failed(self, error: str) -> None:
        """Mark file as failed."""
        self.status = FileStatus.FAILED
        self.processing_error = error
