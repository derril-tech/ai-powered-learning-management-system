"""
Assessment models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, Float, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel


class AssessmentType(str, Enum):
    """Assessment types."""
    QUIZ = "quiz"
    EXAM = "exam"
    ASSIGNMENT = "assignment"
    PROJECT = "project"
    SURVEY = "survey"


class QuestionType(str, Enum):
    """Question types."""
    MULTIPLE_CHOICE = "multiple_choice"
    SINGLE_CHOICE = "single_choice"
    TRUE_FALSE = "true_false"
    FILL_BLANK = "fill_blank"
    SHORT_ANSWER = "short_answer"
    ESSAY = "essay"
    MATCHING = "matching"
    ORDERING = "ordering"
    HOTSPOT = "hotspot"
    DRAG_DROP = "drag_drop"


class AssessmentStatus(str, Enum):
    """Assessment status."""
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"
    SCHEDULED = "scheduled"


class AttemptStatus(str, Enum):
    """Assessment attempt status."""
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ABANDONED = "abandoned"
    TIMED_OUT = "timed_out"


class Assessment(BaseModel):
    """Assessment model."""
    
    # Basic info
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Course relationship
    course_id: Mapped[str] = mapped_column(String(36), ForeignKey("course.id"), nullable=False)
    
    # Assessment details
    assessment_type: Mapped[AssessmentType] = mapped_column(SQLEnum(AssessmentType), default=AssessmentType.QUIZ, nullable=False)
    status: Mapped[AssessmentStatus] = mapped_column(SQLEnum(AssessmentStatus), default=AssessmentStatus.DRAFT, nullable=False)
    
    # Structure
    order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_questions: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_points: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Settings
    time_limit: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # in minutes
    passing_score: Mapped[float] = mapped_column(Float, default=80.0, nullable=False)  # percentage
    max_attempts: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    
    # Display settings
    show_results: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    show_correct_answers: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    randomize_questions: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    randomize_answers: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Scheduling
    available_from: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    available_until: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Prerequisites
    prerequisites: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Instructions
    instructions: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Statistics
    attempt_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    average_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pass_rate: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    course: Mapped["Course"] = relationship("Course", back_populates="assessments")
    questions: Mapped[list["Question"]] = relationship("Question", back_populates="assessment", order_by="Question.order")
    attempts: Mapped[list["AssessmentAttempt"]] = relationship("AssessmentAttempt", back_populates="assessment")
    
    def __repr__(self) -> str:
        return f"<Assessment(id={self.id}, title={self.title}, type={self.assessment_type})>"
    
    @property
    def is_published(self) -> bool:
        """Check if assessment is published."""
        return self.status == AssessmentStatus.PUBLISHED
    
    @property
    def is_available(self) -> bool:
        """Check if assessment is currently available."""
        now = datetime.utcnow()
        
        if self.available_from and now < self.available_from:
            return False
        
        if self.available_until and now > self.available_until:
            return False
        
        return self.is_published
    
    @property
    def time_limit_formatted(self) -> str:
        """Get formatted time limit."""
        if not self.time_limit:
            return "No limit"
        
        hours = self.time_limit // 60
        minutes = self.time_limit % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        else:
            return f"{minutes}m"
    
    def update_statistics(self) -> None:
        """Update assessment statistics."""
        # This would be called after attempts are completed
        pass


class Question(BaseModel):
    """Question model."""
    
    # Foreign key
    assessment_id: Mapped[str] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=False)
    
    # Question details
    question_text: Mapped[str] = mapped_column(Text, nullable=False)
    question_type: Mapped[QuestionType] = mapped_column(SQLEnum(QuestionType), nullable=False)
    
    # Structure
    order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    points: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    
    # Content
    content: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    content_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Media
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    audio_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    video_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Settings
    is_required: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    allow_partial_credit: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Hints and feedback
    hint: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    feedback_correct: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    feedback_incorrect: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="questions")
    answers: Mapped[list["Answer"]] = relationship("Answer", back_populates="question", order_by="Answer.order")
    
    def __repr__(self) -> str:
        return f"<Question(id={self.id}, type={self.question_type}, order={self.order})>"
    
    @property
    def correct_answers(self) -> list["Answer"]:
        """Get correct answers for this question."""
        return [answer for answer in self.answers if answer.is_correct]
    
    @property
    def has_multiple_correct_answers(self) -> bool:
        """Check if question has multiple correct answers."""
        return len(self.correct_answers) > 1


class Answer(BaseModel):
    """Answer model."""
    
    # Foreign key
    question_id: Mapped[str] = mapped_column(String(36), ForeignKey("question.id"), nullable=False)
    
    # Answer details
    answer_text: Mapped[str] = mapped_column(Text, nullable=False)
    is_correct: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Structure
    order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Content
    content: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    content_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Media
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Scoring
    points: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Feedback
    feedback: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    question: Mapped["Question"] = relationship("Question", back_populates="answers")
    
    def __repr__(self) -> str:
        return f"<Answer(id={self.id}, is_correct={self.is_correct}, order={self.order})>"


class AssessmentAttempt(BaseModel):
    """Assessment attempt model."""
    
    # Foreign keys
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("user.id"), nullable=False)
    assessment_id: Mapped[str] = mapped_column(String(36), ForeignKey("assessment.id"), nullable=False)
    
    # Attempt details
    attempt_number: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    status: Mapped[AttemptStatus] = mapped_column(SQLEnum(AttemptStatus), default=AttemptStatus.IN_PROGRESS, nullable=False)
    
    # Timing
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    time_spent: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # in seconds
    
    # Scoring
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    percentage: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    passed: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    
    # Answers
    answers: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)  # Store user answers
    answers_data: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)  # Additional answer data
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Relationships
    user: Mapped["User"] = relationship("User")
    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="attempts")
    
    def __repr__(self) -> str:
        return f"<AssessmentAttempt(user_id={self.user_id}, assessment_id={self.assessment_id}, status={self.status})>"
    
    @property
    def is_completed(self) -> bool:
        """Check if attempt is completed."""
        return self.status == AttemptStatus.COMPLETED
    
    @property
    def time_spent_formatted(self) -> str:
        """Get formatted time spent."""
        if not self.time_spent:
            return "Unknown"
        
        hours = self.time_spent // 3600
        minutes = (self.time_spent % 3600) // 60
        seconds = self.time_spent % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m {seconds}s"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
    
    def complete_attempt(self, score: float, max_score: float) -> None:
        """Complete the assessment attempt."""
        self.status = AttemptStatus.COMPLETED
        self.completed_at = datetime.utcnow()
        self.score = score
        self.max_score = max_score
        self.percentage = (score / max_score) * 100 if max_score > 0 else 0
        
        # Check if passed
        assessment = self.assessment
        if assessment:
            self.passed = self.percentage >= assessment.passing_score
        
        # Calculate time spent
        if self.started_at and self.completed_at:
            self.time_spent = int((self.completed_at - self.started_at).total_seconds())
