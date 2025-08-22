"""
Tenant models for AstraLearn AI.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, String, Text, Integer, Float
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, ForeignKey

from .base import BaseModel


class TenantStatus(str, Enum):
    """Tenant status."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    PENDING = "pending"


class TenantPlan(str, Enum):
    """Tenant subscription plans."""
    FREE = "free"
    BASIC = "basic"
    PROFESSIONAL = "professional"
    ENTERPRISE = "enterprise"
    CUSTOM = "custom"


class Tenant(BaseModel):
    """Tenant model for multi-tenancy."""
    
    # Basic info
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    domain: Mapped[Optional[str]] = mapped_column(String(255), nullable=True, unique=True)
    
    # Contact info
    email: Mapped[str] = mapped_column(String(255), nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    website: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Address
    address_line1: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    address_line2: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    state: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    postal_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    country: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Status and plan
    status: Mapped[TenantStatus] = mapped_column(SQLEnum(TenantStatus), default=TenantStatus.PENDING, nullable=False)
    plan: Mapped[TenantPlan] = mapped_column(SQLEnum(TenantPlan), default=TenantPlan.FREE, nullable=False)
    
    # Subscription
    subscription_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    subscription_start: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    subscription_end: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    auto_renew: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Limits and usage
    max_users: Mapped[int] = mapped_column(Integer, default=10, nullable=False)
    max_courses: Mapped[int] = mapped_column(Integer, default=50, nullable=False)
    max_storage_gb: Mapped[int] = mapped_column(Integer, default=10, nullable=False)
    current_users: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    current_courses: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    current_storage_gb: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Branding
    logo_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    favicon_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    primary_color: Mapped[Optional[str]] = mapped_column(String(7), nullable=True)  # Hex color
    secondary_color: Mapped[Optional[str]] = mapped_column(String(7), nullable=True)  # Hex color
    
    # Settings
    timezone: Mapped[str] = mapped_column(String(50), default="UTC", nullable=False)
    locale: Mapped[str] = mapped_column(String(10), default="en-US", nullable=False)
    currency: Mapped[str] = mapped_column(String(3), default="USD", nullable=False)
    
    # Features
    features: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    # Additional data
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    def __repr__(self) -> str:
        return f"<Tenant(id={self.id}, name={self.name}, status={self.status})>"
    
    @property
    def is_active(self) -> bool:
        """Check if tenant is active."""
        return self.status == TenantStatus.ACTIVE
    
    @property
    def is_subscription_active(self) -> bool:
        """Check if subscription is active."""
        if self.subscription_end is None:
            return True
        return datetime.utcnow() < self.subscription_end
    
    @property
    def user_usage_percentage(self) -> float:
        """Get user usage percentage."""
        if self.max_users == 0:
            return 0.0
        return (self.current_users / self.max_users) * 100
    
    @property
    def course_usage_percentage(self) -> float:
        """Get course usage percentage."""
        if self.max_courses == 0:
            return 0.0
        return (self.current_courses / self.max_courses) * 100
    
    @property
    def storage_usage_percentage(self) -> float:
        """Get storage usage percentage."""
        if self.max_storage_gb == 0:
            return 0.0
        return (self.current_storage_gb / self.max_storage_gb) * 100
    
    def can_add_user(self) -> bool:
        """Check if tenant can add more users."""
        return self.current_users < self.max_users
    
    def can_add_course(self) -> bool:
        """Check if tenant can add more courses."""
        return self.current_courses < self.max_courses
    
    def can_add_storage(self, size_gb: float) -> bool:
        """Check if tenant can add more storage."""
        return (self.current_storage_gb + size_gb) <= self.max_storage_gb


class TenantSettings(BaseModel):
    """Tenant settings model."""
    
    # Foreign key
    tenant_id: Mapped[str] = mapped_column(String(36), ForeignKey("tenant.id"), nullable=False)
    
    # General settings
    site_name: Mapped[str] = mapped_column(String(255), nullable=False)
    site_description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    site_keywords: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Email settings
    email_from_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    email_from_address: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    email_reply_to: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Social media
    facebook_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    twitter_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    linkedin_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    youtube_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Contact info
    contact_email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    contact_phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    support_email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Legal
    privacy_policy_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    terms_of_service_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    cookie_policy_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Features
    enable_registration: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    enable_social_login: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    enable_ai_features: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    enable_analytics: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    enable_notifications: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Security
    require_email_verification: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    require_strong_passwords: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    enable_two_factor: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    session_timeout_minutes: Mapped[int] = mapped_column(Integer, default=60, nullable=False)
    
    # Content
    allow_file_uploads: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    max_file_size_mb: Mapped[int] = mapped_column(Integer, default=100, nullable=False)
    allowed_file_types: Mapped[Optional[list]] = mapped_column(JSONB, nullable=True)
    
    # Additional data
    custom_settings: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    metadata: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    
    def __repr__(self) -> str:
        return f"<TenantSettings(tenant_id={self.tenant_id})>"
