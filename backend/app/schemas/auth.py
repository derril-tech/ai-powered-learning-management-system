"""
Authentication schemas for AstraLearn AI.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, validator

from app.models import UserRole, UserStatus


class Token(BaseModel):
    """Token response schema."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user_id: str
    scopes: list[str] = []


class TokenData(BaseModel):
    """Token data schema."""
    user_id: Optional[str] = None
    scopes: list[str] = []


class UserLogin(BaseModel):
    """User login request schema."""
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=1, description="User password")
    remember_me: bool = Field(False, description="Remember user session")
    
    @validator('email')
    def validate_email(cls, v):
        return v.lower().strip()


class UserRegister(BaseModel):
    """User registration request schema."""
    email: EmailStr = Field(..., description="User email address")
    username: Optional[str] = Field(None, min_length=3, max_length=50, description="Username")
    password: str = Field(..., min_length=8, description="User password")
    confirm_password: str = Field(..., description="Password confirmation")
    first_name: Optional[str] = Field(None, max_length=100, description="First name")
    last_name: Optional[str] = Field(None, max_length=100, description="Last name")
    agree_to_terms: bool = Field(..., description="Agreement to terms and conditions")
    
    @validator('email')
    def validate_email(cls, v):
        return v.lower().strip()
    
    @validator('username')
    def validate_username(cls, v):
        if v:
            # Remove spaces and convert to lowercase
            v = v.lower().replace(' ', '')
            # Only allow alphanumeric and underscore
            if not v.replace('_', '').isalnum():
                raise ValueError('Username can only contain letters, numbers, and underscores')
        return v
    
    @validator('confirm_password')
    def validate_confirm_password(cls, v, values):
        if 'password' in values and v != values['password']:
            raise ValueError('Passwords do not match')
        return v
    
    @validator('agree_to_terms')
    def validate_agree_to_terms(cls, v):
        if not v:
            raise ValueError('You must agree to the terms and conditions')
        return v


class UserProfileUpdate(BaseModel):
    """User profile update request schema."""
    first_name: Optional[str] = Field(None, max_length=100, description="First name")
    last_name: Optional[str] = Field(None, max_length=100, description="Last name")
    display_name: Optional[str] = Field(None, max_length=100, description="Display name")
    bio: Optional[str] = Field(None, max_length=1000, description="User bio")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    website: Optional[str] = Field(None, max_length=255, description="Website URL")
    country: Optional[str] = Field(None, max_length=100, description="Country")
    city: Optional[str] = Field(None, max_length=100, description="City")
    timezone: Optional[str] = Field(None, max_length=50, description="Timezone")
    company: Optional[str] = Field(None, max_length=100, description="Company")
    job_title: Optional[str] = Field(None, max_length=100, description="Job title")
    experience_years: Optional[int] = Field(None, ge=0, le=50, description="Years of experience")
    education_level: Optional[str] = Field(None, max_length=50, description="Education level")
    field_of_study: Optional[str] = Field(None, max_length=100, description="Field of study")
    linkedin_url: Optional[str] = Field(None, max_length=255, description="LinkedIn URL")
    twitter_url: Optional[str] = Field(None, max_length=255, description="Twitter URL")
    github_url: Optional[str] = Field(None, max_length=255, description="GitHub URL")
    is_public: Optional[bool] = Field(None, description="Make profile public")


class PasswordChange(BaseModel):
    """Password change request schema."""
    current_password: str = Field(..., description="Current password")
    new_password: str = Field(..., min_length=8, description="New password")
    confirm_password: str = Field(..., description="Password confirmation")
    
    @validator('confirm_password')
    def validate_confirm_password(cls, v, values):
        if 'new_password' in values and v != values['new_password']:
            raise ValueError('Passwords do not match')
        return v


class PasswordResetRequest(BaseModel):
    """Password reset request schema."""
    email: EmailStr = Field(..., description="User email address")
    
    @validator('email')
    def validate_email(cls, v):
        return v.lower().strip()


class PasswordReset(BaseModel):
    """Password reset schema."""
    token: str = Field(..., description="Password reset token")
    new_password: str = Field(..., min_length=8, description="New password")
    confirm_password: str = Field(..., description="Password confirmation")
    
    @validator('confirm_password')
    def validate_confirm_password(cls, v, values):
        if 'new_password' in values and v != values['new_password']:
            raise ValueError('Passwords do not match')
        return v


class EmailVerification(BaseModel):
    """Email verification schema."""
    token: str = Field(..., description="Email verification token")


class EmailVerificationRequest(BaseModel):
    """Email verification request schema."""
    email: EmailStr = Field(..., description="User email address")
    
    @validator('email')
    def validate_email(cls, v):
        return v.lower().strip()


class UserResponse(BaseModel):
    """User response schema."""
    id: str
    email: str
    username: Optional[str]
    role: UserRole
    status: UserStatus
    email_verified: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class UserProfileResponse(BaseModel):
    """User profile response schema."""
    id: str
    user_id: str
    first_name: Optional[str]
    last_name: Optional[str]
    display_name: Optional[str]
    bio: Optional[str]
    phone: Optional[str]
    website: Optional[str]
    country: Optional[str]
    city: Optional[str]
    timezone: Optional[str]
    company: Optional[str]
    job_title: Optional[str]
    experience_years: Optional[int]
    education_level: Optional[str]
    field_of_study: Optional[str]
    linkedin_url: Optional[str]
    twitter_url: Optional[str]
    github_url: Optional[str]
    avatar_url: Optional[str]
    cover_image_url: Optional[str]
    is_public: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class UserWithProfileResponse(BaseModel):
    """User with profile response schema."""
    user: UserResponse
    profile: Optional[UserProfileResponse]
    
    @property
    def full_name(self) -> str:
        """Get full name."""
        if self.profile:
            if self.profile.first_name and self.profile.last_name:
                return f"{self.profile.first_name} {self.profile.last_name}"
            elif self.profile.first_name:
                return self.profile.first_name
            elif self.profile.last_name:
                return self.profile.last_name
            else:
                return self.profile.display_name or "Unknown"
        return "Unknown"
    
    @property
    def initials(self) -> str:
        """Get user initials."""
        if self.profile:
            if self.profile.first_name and self.profile.last_name:
                return f"{self.profile.first_name[0]}{self.profile.last_name[0]}".upper()
            elif self.profile.first_name:
                return self.profile.first_name[0].upper()
            elif self.profile.last_name:
                return self.profile.last_name[0].upper()
            else:
                return "U"
        return "U"


class LoginResponse(BaseModel):
    """Login response schema."""
    token: Token
    user: UserWithProfileResponse


class RegisterResponse(BaseModel):
    """Registration response schema."""
    message: str
    user: UserResponse
    verification_required: bool


class PasswordStrengthResponse(BaseModel):
    """Password strength response schema."""
    is_valid: bool
    strength: str
    errors: list[str]
    suggestions: list[str] = []


class SessionInfo(BaseModel):
    """Session information schema."""
    user_id: str
    session_id: str
    created_at: datetime
    expires_at: datetime
    ip_address: Optional[str]
    user_agent: Optional[str]
    is_active: bool


class LogoutResponse(BaseModel):
    """Logout response schema."""
    message: str
    session_terminated: bool


class RefreshTokenRequest(BaseModel):
    """Refresh token request schema."""
    refresh_token: str = Field(..., description="Refresh token")


class RefreshTokenResponse(BaseModel):
    """Refresh token response schema."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class APIKeyCreate(BaseModel):
    """API key creation request schema."""
    name: str = Field(..., min_length=1, max_length=100, description="API key name")
    scopes: list[str] = Field(default=[], description="API key scopes")
    expires_in_days: Optional[int] = Field(None, ge=1, le=365, description="Expiration in days")


class APIKeyResponse(BaseModel):
    """API key response schema."""
    id: str
    name: str
    key: str
    scopes: list[str]
    created_at: datetime
    expires_at: Optional[datetime]
    last_used_at: Optional[datetime]
    is_active: bool
    
    class Config:
        from_attributes = True


class TwoFactorSetup(BaseModel):
    """Two-factor authentication setup schema."""
    enable: bool = Field(..., description="Enable or disable 2FA")
    method: Optional[str] = Field(None, description="2FA method (totp, sms, email)")


class TwoFactorVerify(BaseModel):
    """Two-factor authentication verification schema."""
    code: str = Field(..., min_length=6, max_length=6, description="2FA verification code")


class SocialLogin(BaseModel):
    """Social login request schema."""
    provider: str = Field(..., description="Social login provider (google, facebook, github)")
    token: str = Field(..., description="Social login token")
    redirect_uri: Optional[str] = Field(None, description="Redirect URI after login")


class SocialLoginResponse(BaseModel):
    """Social login response schema."""
    token: Token
    user: UserWithProfileResponse
    is_new_user: bool
    provider: str
