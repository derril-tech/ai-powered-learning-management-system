"""
AI models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Float, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class ConversationType(str, Enum):
    """AI conversation types."""
    GENERAL = "general"
    COURSE_HELP = "course_help"
    ASSESSMENT_HELP = "assessment_help"
    CONTENT_GENERATION = "content_generation"
    FEEDBACK = "feedback"
    TUTORING = "tutoring"


class MessageRole(str, Enum):
    """Message roles in AI conversations."""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class ContentType(str, Enum):
    """AI generated content types."""
    LESSON = "lesson"
    QUIZ = "quiz"
    ASSESSMENT = "assessment"
    SUMMARY = "summary"
    EXPLANATION = "explanation"
    FEEDBACK = "feedback"
    SUGGESTION = "suggestion"


class FeedbackType(str, Enum):
    """AI feedback types."""
    ASSESSMENT = "assessment"
    ESSAY = "essay"
    CODE = "code"
    PRESENTATION = "presentation"
    PROJECT = "project"


class AIConversation(BaseModel):
    """AI conversation model."""
    
    # Foreign key
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    
    # Conversation details
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    conversation_type: Mapped[ConversationType] = mapped_column(SQLEnum(ConversationType), default=ConversationType.GENERAL, nullable=False)
    
    # Context
    course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Settings
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    max_messages: Mapped[int] = mapped_column(Integer, default=50, nullable=False)
    
    # Statistics
    message_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Additional data
    context_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="ai_conversations")
    course: Mapped[Optional["Course"]] = relationship("Course")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    messages: Mapped[list["AIMessage"]] = relationship("AIMessage", back_populates="conversation", order_by="AIMessage.created_at")
    
    def __repr__(self) -> str:
        return f"<AIConversation(id={self.id}, type={self.conversation_type}, user_id={self.user_id})>"
    
    @property
    def is_full(self) -> bool:
        """Check if conversation has reached max messages."""
        return self.message_count >= self.max_messages
    
    def add_message(self, role: MessageRole, content: str, tokens: int = 0) -> "AIMessage":
        """Add a message to the conversation."""
        message = AIMessage(
            conversation_id=self.id,
            role=role,
            content=content,
            tokens=tokens
        )
        self.message_count += 1
        self.total_tokens += tokens
        return message


class AIMessage(BaseModel):
    """AI message model."""
    
    # Foreign key
    conversation_id: Mapped[str] = mapped_column(String(36), ForeignKey("aiconversation.id"), nullable=False)
    
    # Message details
    role: Mapped[MessageRole] = mapped_column(SQLEnum(MessageRole), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Token tracking
    tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    conversation: Mapped["AIConversation"] = relationship("AIConversation", back_populates="messages")
    
    def __repr__(self) -> str:
        return f"<AIMessage(id={self.id}, role={self.role}, conversation_id={self.conversation_id})>"


class AIGeneratedContent(BaseModel):
    """AI generated content model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    conversation_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("aiconversation.id"), nullable=True)
    
    # Content details
    content_type: Mapped[ContentType] = mapped_column(SQLEnum(ContentType), nullable=False)
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Context
    course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Generation details
    prompt: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    model_used: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    tokens_used: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    generation_time: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # in seconds
    
    # Quality metrics
    confidence_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    quality_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Usage tracking
    is_used: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    used_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Additional data
    content_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User")
    conversation: Mapped[Optional["AIConversation"]] = relationship("AIConversation")
    course: Mapped[Optional["Course"]] = relationship("Course")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    
    def __repr__(self) -> str:
        return f"<AIGeneratedContent(id={self.id}, type={self.content_type}, user_id={self.user_id})>"
    
    def mark_as_used(self) -> None:
        """Mark content as used."""
        self.is_used = True
        self.used_at = datetime.utcnow()


class AIFeedback(BaseModel):
    """AI feedback model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    feedback_type: Mapped[FeedbackType] = mapped_column(SQLEnum(FeedbackType), nullable=False)
    
    # Content being reviewed
    content_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)  # Generic reference
    content_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    original_content: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Feedback details
    feedback_text: Mapped[str] = mapped_column(Text, nullable=False)
    suggestions: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    corrections: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Scoring
    overall_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    criteria_scores: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Generation details
    model_used: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    tokens_used: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    generation_time: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # in seconds
    
    # Context
    course_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("course.id"), nullable=True)
    lesson_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("lesson.id"), nullable=True)
    assessment_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User")
    course: Mapped[Optional["Course"]] = relationship("Course")
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson")
    assessment: Mapped[Optional["Assessment"]] = relationship("Assessment")
    
    def __repr__(self) -> str:
        return f"<AIFeedback(id={self.id}, type={self.feedback_type}, user_id={self.user_id})>"
    
    @property
    def score_percentage(self) -> Optional[float]:
        """Get score as percentage."""
        if self.overall_score is not None:
            return self.overall_score * 100
        return None
    
    @property
    def grade(self) -> Optional[str]:
        """Get letter grade based on score."""
        if self.overall_score is None:
            return None
        
        score = self.overall_score * 100
        
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
