"""
Notification models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class NotificationType(str, Enum):
    """Notification types."""
    SYSTEM = "system"
    COURSE = "course"
    ASSESSMENT = "assessment"
    ACHIEVEMENT = "achievement"
    REMINDER = "reminder"
    ANNOUNCEMENT = "announcement"
    MESSAGE = "message"
    AI_FEEDBACK = "ai_feedback"
    CERTIFICATE = "certificate"
    PAYMENT = "payment"


class NotificationStatus(str, Enum):
    """Notification status."""
    PENDING = "pending"
    SENT = "sent"
    DELIVERED = "delivered"
    READ = "read"
    FAILED = "failed"
    CANCELLED = "cancelled"


class NotificationPriority(str, Enum):
    """Notification priority levels."""
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"


class Notification(BaseModel):
    """Notification model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    
    # Notification details
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    notification_type: Mapped[NotificationType] = mapped_column(SQLEnum(NotificationType), nullable=False)
    priority: Mapped[NotificationPriority] = mapped_column(SQLEnum(NotificationPriority), default=NotificationPriority.NORMAL, nullable=False)
    
    # Status and delivery
    status: Mapped[NotificationStatus] = mapped_column(SQLEnum(NotificationStatus), default=NotificationStatus.PENDING, nullable=False)
    sent_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    delivered_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    read_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Context
    course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Action data
    action_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    action_text: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Delivery channels
    email_sent: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    push_sent: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    in_app_sent: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Scheduling
    scheduled_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    expires_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Additional data
    data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="notifications")
    course: Mapped[Optional["Course"]] = relationship("Course")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    
    def __repr__(self) -> str:
        return f"<Notification(id={self.id}, type={self.notification_type}, user_id={self.user_id})>"
    
    @property
    def is_read(self) -> bool:
        """Check if notification is read."""
        return self.status == NotificationStatus.READ
    
    @property
    def is_expired(self) -> bool:
        """Check if notification is expired."""
        if self.expires_at is None:
            return False
        return datetime.utcnow() > self.expires_at
    
    @property
    def is_scheduled(self) -> bool:
        """Check if notification is scheduled for future delivery."""
        if self.scheduled_at is None:
            return False
        return datetime.utcnow() < self.scheduled_at
    
    def mark_as_sent(self) -> None:
        """Mark notification as sent."""
        self.status = NotificationStatus.SENT
        self.sent_at = datetime.utcnow()
    
    def mark_as_delivered(self) -> None:
        """Mark notification as delivered."""
        self.status = NotificationStatus.DELIVERED
        self.delivered_at = datetime.utcnow()
    
    def mark_as_read(self) -> None:
        """Mark notification as read."""
        self.status = NotificationStatus.READ
        self.read_at = datetime.utcnow()
    
    def mark_as_failed(self) -> None:
        """Mark notification as failed."""
        self.status = NotificationStatus.FAILED
