"""
Authentication service for AstraLearn AI.
"""

from datetime import datetime, timedelta
from typing import Optional, Tuple

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import (
    verify_password, get_password_hash, create_access_token, create_refresh_token,
    generate_password_reset_token, verify_password_reset_token,
    generate_email_verification_token, verify_email_verification_token,
    validate_password_strength, generate_secure_random_string
)
from app.core.logging import get_logger
from app.models import User, UserProfile, UserRole, UserStatus
from app.schemas.auth import (
    UserLogin, UserRegister, PasswordChange, PasswordResetRequest,
    PasswordReset, EmailVerificationRequest, UserProfileUpdate
)

logger = get_logger(__name__)


class AuthService:
    """Authentication service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password."""
        try:
            # Get user by email
            result = await self.db.execute(
                select(User).where(User.email == email.lower())
            )
            user = result.scalar_one_or_none()
            
            if not user:
                logger.warning(f"Login attempt with non-existent email: {email}")
                return None
            
            # Check if user is active
            if not user.is_active:
                logger.warning(f"Login attempt for inactive user: {user.id}")
                return None
            
            # Check if user is locked
            if user.is_locked:
                logger.warning(f"Login attempt for locked user: {user.id}")
                return None
            
            # Verify password
            if not verify_password(password, user.hashed_password):
                # Increment failed login attempts
                user.increment_failed_login()
                
                # Lock account if too many failed attempts
                if user.failed_login_attempts >= 5:
                    user.lock_account()
                    logger.warning(f"Account locked due to too many failed attempts: {user.id}")
                
                await self.db.commit()
                logger.warning(f"Failed login attempt for user: {user.id}")
                return None
            
            # Reset failed login attempts on successful login
            user.reset_failed_login()
            user.last_login = datetime.utcnow()
            await self.db.commit()
            
            logger.info(f"Successful login for user: {user.id}")
            return user
            
        except Exception as e:
            logger.error(f"Error during user authentication: {e}")
            await self.db.rollback()
            return None
    
    async def create_user(self, user_data: UserRegister) -> Tuple[Optional[User], Optional[str]]:
        """Create a new user."""
        try:
            # Check if email already exists
            result = await self.db.execute(
                select(User).where(User.email == user_data.email.lower())
            )
            if result.scalar_one_or_none():
                return None, "Email already registered"
            
            # Check if username already exists (if provided)
            if user_data.username:
                result = await self.db.execute(
                    select(User).where(User.username == user_data.username.lower())
                )
                if result.scalar_one_or_none():
                    return None, "Username already taken"
            
            # Validate password strength
            password_validation = validate_password_strength(user_data.password)
            if not password_validation["is_valid"]:
                return None, f"Password validation failed: {', '.join(password_validation['errors'])}"
            
            # Create user
            user = User(
                email=user_data.email.lower(),
                username=user_data.username.lower() if user_data.username else None,
                hashed_password=get_password_hash(user_data.password),
                role=UserRole.STUDENT,
                status=UserStatus.PENDING,
                email_verified=False
            )
            
            self.db.add(user)
            await self.db.flush()
            
            # Create user profile
            profile = UserProfile(
                user_id=user.id,
                first_name=user_data.first_name,
                last_name=user_data.last_name,
                display_name=user_data.display_name or user_data.username or user_data.first_name
            )
            
            self.db.add(profile)
            await self.db.commit()
            
            logger.info(f"New user created: {user.id}")
            return user, None
            
        except Exception as e:
            logger.error(f"Error creating user: {e}")
            await self.db.rollback()
            return None, "Failed to create user"
    
    async def login_user(self, login_data: UserLogin) -> Tuple[Optional[dict], Optional[str]]:
        """Login user and return tokens."""
        try:
            # Authenticate user
            user = await self.authenticate_user(login_data.email, login_data.password)
            if not user:
                return None, "Invalid email or password"
            
            # Generate tokens
            access_token_expires = timedelta(
                minutes=30 if not login_data.remember_me else 60 * 24 * 7  # 7 days
            )
            
            access_token = create_access_token(
                subject=user.id,
                expires_delta=access_token_expires,
                user_data={
                    "email": user.email,
                    "role": user.role.value,
                    "username": user.username
                }
            )
            
            refresh_token = create_refresh_token(subject=user.id)
            
            # Get user profile
            result = await self.db.execute(
                select(UserProfile).where(UserProfile.user_id == user.id)
            )
            profile = result.scalar_one_or_none()
            
            return {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "token_type": "bearer",
                "expires_in": int(access_token_expires.total_seconds()),
                "user": user,
                "profile": profile
            }, None
            
        except Exception as e:
            logger.error(f"Error during user login: {e}")
            return None, "Login failed"
    
    async def change_password(
        self, 
        user: User, 
        password_data: PasswordChange
    ) -> Tuple[bool, Optional[str]]:
        """Change user password."""
        try:
            # Verify current password
            if not verify_password(password_data.current_password, user.hashed_password):
                return False, "Current password is incorrect"
            
            # Validate new password strength
            password_validation = validate_password_strength(password_data.new_password)
            if not password_validation["is_valid"]:
                return False, f"Password validation failed: {', '.join(password_validation['errors'])}"
            
            # Update password
            user.hashed_password = get_password_hash(password_data.new_password)
            user.updated_at = datetime.utcnow()
            
            await self.db.commit()
            
            logger.info(f"Password changed for user: {user.id}")
            return True, None
            
        except Exception as e:
            logger.error(f"Error changing password: {e}")
            await self.db.rollback()
            return False, "Failed to change password"
    
    async def request_password_reset(
        self, 
        reset_data: PasswordResetRequest
    ) -> Tuple[bool, Optional[str]]:
        """Request password reset."""
        try:
            # Get user by email
            result = await self.db.execute(
                select(User).where(User.email == reset_data.email.lower())
            )
            user = result.scalar_one_or_none()
            
            if not user:
                # Don't reveal if email exists or not
                logger.info(f"Password reset requested for email: {reset_data.email}")
                return True, None
            
            # Generate reset token
            reset_token = generate_password_reset_token(user.email)
            
            # TODO: Send email with reset token
            # For now, just log it
            logger.info(f"Password reset token generated for user {user.id}: {reset_token}")
            
            return True, None
            
        except Exception as e:
            logger.error(f"Error requesting password reset: {e}")
            return False, "Failed to request password reset"
    
    async def reset_password(
        self, 
        reset_data: PasswordReset
    ) -> Tuple[bool, Optional[str]]:
        """Reset user password."""
        try:
            # Verify reset token
            email = verify_password_reset_token(reset_data.token)
            if not email:
                return False, "Invalid or expired reset token"
            
            # Get user by email
            result = await self.db.execute(
                select(User).where(User.email == email.lower())
            )
            user = result.scalar_one_or_none()
            
            if not user:
                return False, "User not found"
            
            # Validate new password strength
            password_validation = validate_password_strength(reset_data.new_password)
            if not password_validation["is_valid"]:
                return False, f"Password validation failed: {', '.join(password_validation['errors'])}"
            
            # Update password
            user.hashed_password = get_password_hash(reset_data.new_password)
            user.updated_at = datetime.utcnow()
            
            await self.db.commit()
            
            logger.info(f"Password reset for user: {user.id}")
            return True, None
            
        except Exception as e:
            logger.error(f"Error resetting password: {e}")
            await self.db.rollback()
            return False, "Failed to reset password"
    
    async def request_email_verification(
        self, 
        verification_data: EmailVerificationRequest
    ) -> Tuple[bool, Optional[str]]:
        """Request email verification."""
        try:
            # Get user by email
            result = await self.db.execute(
                select(User).where(User.email == verification_data.email.lower())
            )
            user = result.scalar_one_or_none()
            
            if not user:
                return False, "User not found"
            
            if user.email_verified:
                return False, "Email already verified"
            
            # Generate verification token
            verification_token = generate_email_verification_token(user.email)
            
            # TODO: Send email with verification token
            # For now, just log it
            logger.info(f"Email verification token generated for user {user.id}: {verification_token}")
            
            return True, None
            
        except Exception as e:
            logger.error(f"Error requesting email verification: {e}")
            return False, "Failed to request email verification"
    
    async def verify_email(
        self, 
        verification_data: EmailVerification
    ) -> Tuple[bool, Optional[str]]:
        """Verify user email."""
        try:
            # Verify token
            email = verify_email_verification_token(verification_data.token)
            if not email:
                return False, "Invalid or expired verification token"
            
            # Get user by email
            result = await self.db.execute(
                select(User).where(User.email == email.lower())
            )
            user = result.scalar_one_or_none()
            
            if not user:
                return False, "User not found"
            
            if user.email_verified:
                return False, "Email already verified"
            
            # Update user
            user.email_verified = True
            user.email_verified_at = datetime.utcnow()
            user.status = UserStatus.ACTIVE
            user.updated_at = datetime.utcnow()
            
            await self.db.commit()
            
            logger.info(f"Email verified for user: {user.id}")
            return True, None
            
        except Exception as e:
            logger.error(f"Error verifying email: {e}")
            await self.db.rollback()
            return False, "Failed to verify email"
    
    async def update_user_profile(
        self, 
        user: User, 
        profile_data: UserProfileUpdate
    ) -> Tuple[bool, Optional[str]]:
        """Update user profile."""
        try:
            # Get user profile
            result = await self.db.execute(
                select(UserProfile).where(UserProfile.user_id == user.id)
            )
            profile = result.scalar_one_or_none()
            
            if not profile:
                # Create profile if it doesn't exist
                profile = UserProfile(user_id=user.id)
                self.db.add(profile)
            
            # Update profile fields
            for field, value in profile_data.dict(exclude_unset=True).items():
                if hasattr(profile, field):
                    setattr(profile, field, value)
            
            profile.updated_at = datetime.utcnow()
            
            await self.db.commit()
            
            logger.info(f"Profile updated for user: {user.id}")
            return True, None
            
        except Exception as e:
            logger.error(f"Error updating user profile: {e}")
            await self.db.rollback()
            return False, "Failed to update profile"
    
    async def get_user_profile(self, user: User) -> Optional[UserProfile]:
        """Get user profile."""
        try:
            result = await self.db.execute(
                select(UserProfile).where(UserProfile.user_id == user.id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            logger.error(f"Error getting user profile: {e}")
            return None
    
    async def delete_user(self, user: User) -> Tuple[bool, Optional[str]]:
        """Delete user account."""
        try:
            # Soft delete user
            user.soft_delete()
            user.updated_at = datetime.utcnow()
            
            await self.db.commit()
            
            logger.info(f"User account deleted: {user.id}")
            return True, None
            
        except Exception as e:
            logger.error(f"Error deleting user: {e}")
            await self.db.rollback()
            return False, "Failed to delete user"
    
    async def refresh_token(self, refresh_token: str) -> Tuple[Optional[dict], Optional[str]]:
        """Refresh access token."""
        try:
            from app.core.security import verify_token
            
            # Verify refresh token
            payload = verify_token(refresh_token)
            if not payload or payload.get("type") != "refresh":
                return None, "Invalid refresh token"
            
            user_id = payload.get("sub")
            if not user_id:
                return None, "Invalid refresh token"
            
            # Get user
            result = await self.db.execute(
                select(User).where(User.id == user_id)
            )
            user = result.scalar_one_or_none()
            
            if not user or not user.is_active or user.is_locked:
                return None, "User not found or inactive"
            
            # Generate new tokens
            access_token = create_access_token(
                subject=user.id,
                user_data={
                    "email": user.email,
                    "role": user.role.value,
                    "username": user.username
                }
            )
            
            new_refresh_token = create_refresh_token(subject=user.id)
            
            return {
                "access_token": access_token,
                "refresh_token": new_refresh_token,
                "token_type": "bearer",
                "expires_in": 30 * 60  # 30 minutes
            }, None
            
        except Exception as e:
            logger.error(f"Error refreshing token: {e}")
            return None, "Failed to refresh token"
