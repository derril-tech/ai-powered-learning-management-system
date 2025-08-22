"""
Security utilities for AstraLearn AI.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, Optional, Union

from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import ValidationError

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT settings
ALGORITHM = "HS256"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Generate password hash."""
    return pwd_context.hash(password)


def create_access_token(
    subject: Union[str, Any], 
    expires_delta: Optional[timedelta] = None,
    scopes: Optional[list] = None,
    user_data: Optional[Dict[str, Any]] = None
) -> str:
    """Create JWT access token."""
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.SECURITY.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    
    to_encode = {
        "exp": expire,
        "sub": str(subject),
        "type": "access",
        "scopes": scopes or [],
        "iat": datetime.utcnow()
    }
    
    if user_data:
        to_encode.update(user_data)
    
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECURITY.SECRET_KEY, 
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def create_refresh_token(
    subject: Union[str, Any],
    expires_delta: Optional[timedelta] = None
) -> str:
    """Create JWT refresh token."""
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            days=settings.SECURITY.REFRESH_TOKEN_EXPIRE_DAYS
        )
    
    to_encode = {
        "exp": expire,
        "sub": str(subject),
        "type": "refresh",
        "iat": datetime.utcnow()
    }
    
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECURITY.SECRET_KEY, 
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """Verify and decode JWT token."""
    try:
        payload = jwt.decode(
            token, 
            settings.SECURITY.SECRET_KEY, 
            algorithms=[ALGORITHM]
        )
        return payload
    except JWTError as e:
        logger.warning(f"JWT decode error: {e}")
        return None
    except ValidationError as e:
        logger.warning(f"Token validation error: {e}")
        return None


def get_token_payload(token: str) -> Optional[Dict[str, Any]]:
    """Get token payload without verification (for debugging)."""
    try:
        payload = jwt.decode(
            token, 
            settings.SECURITY.SECRET_KEY, 
            algorithms=[ALGORITHM],
            options={"verify_signature": False}
        )
        return payload
    except JWTError:
        return None


def is_token_expired(token: str) -> bool:
    """Check if token is expired."""
    payload = verify_token(token)
    if not payload:
        return True
    
    exp = payload.get("exp")
    if not exp:
        return True
    
    return datetime.utcnow() > datetime.fromtimestamp(exp)


def get_token_expiration(token: str) -> Optional[datetime]:
    """Get token expiration time."""
    payload = verify_token(token)
    if not payload:
        return None
    
    exp = payload.get("exp")
    if not exp:
        return None
    
    return datetime.fromtimestamp(exp)


def generate_password_reset_token(email: str) -> str:
    """Generate password reset token."""
    delta = timedelta(hours=settings.SECURITY.PASSWORD_RESET_TOKEN_EXPIRE_HOURS)
    now = datetime.utcnow()
    expires = now + delta
    
    to_encode = {
        "exp": expires,
        "sub": email,
        "type": "password_reset",
        "iat": now
    }
    
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECURITY.SECRET_KEY, 
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def verify_password_reset_token(token: str) -> Optional[str]:
    """Verify password reset token and return email."""
    try:
        payload = jwt.decode(
            token, 
            settings.SECURITY.SECRET_KEY, 
            algorithms=[ALGORITHM]
        )
        email: str = payload.get("sub")
        token_type: str = payload.get("type")
        
        if email is None or token_type != "password_reset":
            return None
        
        return email
    except JWTError:
        return None


def generate_email_verification_token(email: str) -> str:
    """Generate email verification token."""
    delta = timedelta(hours=settings.SECURITY.EMAIL_VERIFICATION_TOKEN_EXPIRE_HOURS)
    now = datetime.utcnow()
    expires = now + delta
    
    to_encode = {
        "exp": expires,
        "sub": email,
        "type": "email_verification",
        "iat": now
    }
    
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECURITY.SECRET_KEY, 
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def verify_email_verification_token(token: str) -> Optional[str]:
    """Verify email verification token and return email."""
    try:
        payload = jwt.decode(
            token, 
            settings.SECURITY.SECRET_KEY, 
            algorithms=[ALGORITHM]
        )
        email: str = payload.get("sub")
        token_type: str = payload.get("type")
        
        if email is None or token_type != "email_verification":
            return None
        
        return email
    except JWTError:
        return None


def generate_api_key(user_id: str, scopes: Optional[list] = None) -> str:
    """Generate API key for user."""
    now = datetime.utcnow()
    expires = now + timedelta(days=settings.SECURITY.API_KEY_EXPIRE_DAYS)
    
    to_encode = {
        "exp": expires,
        "sub": str(user_id),
        "type": "api_key",
        "scopes": scopes or [],
        "iat": now
    }
    
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECURITY.SECRET_KEY, 
        algorithm=ALGORITHM
    )
    
    return encoded_jwt


def verify_api_key(token: str) -> Optional[Dict[str, Any]]:
    """Verify API key and return payload."""
    try:
        payload = jwt.decode(
            token, 
            settings.SECURITY.SECRET_KEY, 
            algorithms=[ALGORITHM]
        )
        token_type: str = payload.get("type")
        
        if token_type != "api_key":
            return None
        
        return payload
    except JWTError:
        return None


def hash_sensitive_data(data: str) -> str:
    """Hash sensitive data for storage."""
    return pwd_context.hash(data)


def verify_sensitive_data(data: str, hashed_data: str) -> bool:
    """Verify sensitive data against its hash."""
    return pwd_context.verify(data, hashed_data)


def generate_secure_random_string(length: int = 32) -> str:
    """Generate secure random string."""
    import secrets
    import string
    
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def generate_secure_filename(original_filename: str) -> str:
    """Generate secure filename."""
    import hashlib
    import os
    
    # Get file extension
    _, ext = os.path.splitext(original_filename)
    
    # Generate hash of original filename + timestamp
    timestamp = str(datetime.utcnow().timestamp())
    hash_input = f"{original_filename}{timestamp}"
    hash_value = hashlib.sha256(hash_input.encode()).hexdigest()
    
    return f"{hash_value}{ext}"


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe storage."""
    import re
    import unicodedata
    
    # Normalize unicode characters
    filename = unicodedata.normalize('NFKD', filename)
    
    # Remove or replace unsafe characters
    filename = re.sub(r'[^\w\s-]', '', filename)
    filename = re.sub(r'[-\s]+', '-', filename)
    
    # Limit length
    if len(filename) > 255:
        name, ext = os.path.splitext(filename)
        filename = name[:255-len(ext)] + ext
    
    return filename.strip('-')


def validate_password_strength(password: str) -> Dict[str, Any]:
    """Validate password strength."""
    import re
    
    result = {
        "is_valid": True,
        "errors": [],
        "strength": "weak"
    }
    
    # Check minimum length
    if len(password) < settings.SECURITY.MIN_PASSWORD_LENGTH:
        result["is_valid"] = False
        result["errors"].append(f"Password must be at least {settings.SECURITY.MIN_PASSWORD_LENGTH} characters long")
    
    # Check for uppercase letters
    if not re.search(r'[A-Z]', password):
        result["is_valid"] = False
        result["errors"].append("Password must contain at least one uppercase letter")
    
    # Check for lowercase letters
    if not re.search(r'[a-z]', password):
        result["is_valid"] = False
        result["errors"].append("Password must contain at least one lowercase letter")
    
    # Check for numbers
    if not re.search(r'\d', password):
        result["is_valid"] = False
        result["errors"].append("Password must contain at least one number")
    
    # Check for special characters
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        result["is_valid"] = False
        result["errors"].append("Password must contain at least one special character")
    
    # Calculate strength
    if result["is_valid"]:
        score = 0
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        
        if re.search(r'[A-Z]', password):
            score += 1
        if re.search(r'[a-z]', password):
            score += 1
        if re.search(r'\d', password):
            score += 1
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            score += 1
        
        if score >= 5:
            result["strength"] = "strong"
        elif score >= 3:
            result["strength"] = "medium"
        else:
            result["strength"] = "weak"
    
    return result


def rate_limit_key(identifier: str, action: str) -> str:
    """Generate rate limit key."""
    return f"rate_limit:{action}:{identifier}"


def get_client_ip(request) -> str:
    """Get client IP address from request."""
    # Check for forwarded headers
    forwarded_for = request.headers.get("X-Forwarded-For")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()
    
    real_ip = request.headers.get("X-Real-IP")
    if real_ip:
        return real_ip
    
    # Fallback to direct connection
    return request.client.host if request.client else "unknown"
