"""
Database models for AstraLearn AI.
"""

from .user import User, UserProfile, UserRole, UserStatus
from .course import Course, CourseCategory, CourseEnrollment, CourseProgress
from .lesson import Lesson, LessonContent, LessonType, LessonStatus
from .assessment import Assessment, Question, Answer, UserAssessment, AssessmentAttempt
from .ai import AIConversation, AIGeneratedContent, AIFeedback
from .analytics import UserActivity, CourseAnalytics, LearningPath
from .notification import Notification, NotificationType, NotificationStatus
from .file import File, FileType, FileStatus
from .tenant import Tenant, TenantSettings

__all__ = [
    # User models
    "User",
    "UserProfile", 
    "UserRole",
    "UserStatus",
    
    # Course models
    "Course",
    "CourseCategory",
    "CourseEnrollment", 
    "CourseProgress",
    
    # Lesson models
    "Lesson",
    "LessonContent",
    "LessonType",
    "LessonStatus",
    
    # Assessment models
    "Assessment",
    "Question",
    "Answer", 
    "UserAssessment",
    "AssessmentAttempt",
    
    # AI models
    "AIConversation",
    "AIGeneratedContent",
    "AIFeedback",
    
    # Analytics models
    "UserActivity",
    "CourseAnalytics", 
    "LearningPath",
    
    # Notification models
    "Notification",
    "NotificationType",
    "NotificationStatus",
    
    # File models
    "File",
    "FileType",
    "FileStatus",
    
    # Tenant models
    "Tenant",
    "TenantSettings",
]
