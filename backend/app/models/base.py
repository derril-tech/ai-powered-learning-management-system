"""
Base model with common fields and methods.
"""

from datetime import datetime
from typing import Any, Dict, Optional
from uuid import uuid4

from sqlalchemy import Column, DateTime, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from app.core.database import Base


class TimestampMixin:
    """Mixin for timestamp fields."""
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(),
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )


class UUIDMixin:
    """Mixin for UUID primary key."""
    
    id: Mapped[str] = mapped_column(
        String(36), 
        primary_key=True, 
        default=lambda: str(uuid4()),
        nullable=False
    )


class SoftDeleteMixin:
    """Mixin for soft delete functionality."""
    
    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), 
        nullable=True
    )
    
    @property
    def is_deleted(self) -> bool:
        """Check if the record is soft deleted."""
        return self.deleted_at is not None


class AuditMixin:
    """Mixin for audit fields."""
    
    created_by: Mapped[Optional[str]] = mapped_column(
        String(36), 
        nullable=True
    )
    updated_by: Mapped[Optional[str]] = mapped_column(
        String(36), 
        nullable=True
    )


class BaseModel(Base, UUIDMixin, TimestampMixin, SoftDeleteMixin, AuditMixin):
    """Base model with common fields and methods."""
    
    __abstract__ = True
    
    @declared_attr
    def __tablename__(cls) -> str:
        """Generate table name from class name."""
        return cls.__name__.lower()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert model to dictionary."""
        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
        }
    
    def update(self, **kwargs) -> None:
        """Update model attributes."""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    @classmethod
    def get_by_id(cls, db, id: str):
        """Get model by ID."""
        return db.query(cls).filter(cls.id == id, cls.deleted_at.is_(None)).first()
    
    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100):
        """Get all models with pagination."""
        return db.query(cls).filter(cls.deleted_at.is_(None)).offset(skip).limit(limit).all()
    
    @classmethod
    def count(cls, db) -> int:
        """Count all non-deleted models."""
        return db.query(cls).filter(cls.deleted_at.is_(None)).count()
    
    def soft_delete(self) -> None:
        """Soft delete the model."""
        self.deleted_at = datetime.utcnow()
    
    def restore(self) -> None:
        """Restore a soft deleted model."""
        self.deleted_at = None
