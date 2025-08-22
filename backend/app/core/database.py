"""
Database configuration and session management for AstraLearn AI.
Uses SQLAlchemy 2.0 with async support and PostgreSQL.
"""

import asyncio
from typing import AsyncGenerator, Optional
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncEngine,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.pool import NullPool
import structlog

from app.core.config import settings

logger = structlog.get_logger()

# Global database engine and session factory
engine: Optional[AsyncEngine] = None
AsyncSessionLocal: Optional[async_sessionmaker[AsyncSession]] = None


class Base(DeclarativeBase):
    """
    Base class for all database models.
    Provides common functionality and metadata.
    """
    pass


async def init_db() -> None:
    """
    Initialize database connection and create session factory.
    """
    global engine, AsyncSessionLocal
    
    try:
        # Create async engine with connection pooling
        engine = create_async_engine(
            settings.DATABASE_URL,
            echo=settings.DEBUG,
            pool_size=settings.DATABASE_POOL_SIZE,
            max_overflow=settings.DATABASE_MAX_OVERFLOW,
            pool_timeout=settings.DATABASE_POOL_TIMEOUT,
            pool_recycle=settings.DATABASE_POOL_RECYCLE,
            pool_pre_ping=True,  # Verify connections before use
            future=True,  # Use SQLAlchemy 2.0 features
        )
        
        # Create session factory
        AsyncSessionLocal = async_sessionmaker(
            bind=engine,
            class_=AsyncSession,
            expire_on_commit=False,
            autoflush=False,
            autocommit=False,
        )
        
        # Test database connection
        async with engine.begin() as conn:
            await conn.run_sync(lambda sync_conn: sync_conn.execute("SELECT 1"))
        
        logger.info("Database connection established successfully")
        
    except Exception as e:
        logger.error("Failed to initialize database", error=str(e))
        raise


async def close_db() -> None:
    """
    Close database connections and cleanup resources.
    """
    global engine, AsyncSessionLocal
    
    if engine:
        await engine.dispose()
        engine = None
        AsyncSessionLocal = None
        logger.info("Database connections closed")


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency to get database session.
    Yields a database session and ensures it's closed after use.
    """
    if not AsyncSessionLocal:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            logger.error("Database session error", error=str(e))
            raise
        finally:
            await session.close()


async def get_db_session() -> AsyncSession:
    """
    Get a database session without dependency injection.
    Useful for background tasks and scripts.
    """
    if not AsyncSessionLocal:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    
    return AsyncSessionLocal()


async def check_db_connection() -> bool:
    """
    Check if database connection is healthy.
    """
    try:
        if not engine:
            return False
        
        async with engine.begin() as conn:
            await conn.run_sync(lambda sync_conn: sync_conn.execute("SELECT 1"))
        return True
        
    except Exception as e:
        logger.error("Database connection check failed", error=str(e))
        return False


async def create_tables() -> None:
    """
    Create all database tables.
    """
    try:
        if not engine:
            raise RuntimeError("Database not initialized. Call init_db() first.")
        
        # Import all models to ensure they're registered
        from app.models import *  # noqa
        
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        
        logger.info("Database tables created successfully")
        
    except Exception as e:
        logger.error("Failed to create database tables", error=str(e))
        raise


async def drop_tables() -> None:
    """
    Drop all database tables.
    WARNING: This will delete all data!
    """
    try:
        if not engine:
            raise RuntimeError("Database not initialized. Call init_db() first.")
        
        # Import all models to ensure they're registered
        from app.models import *  # noqa
        
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
        
        logger.info("Database tables dropped successfully")
        
    except Exception as e:
        logger.error("Failed to drop database tables", error=str(e))
        raise


async def reset_database() -> None:
    """
    Reset database by dropping and recreating all tables.
    WARNING: This will delete all data!
    """
    try:
        logger.warning("Resetting database - all data will be lost!")
        await drop_tables()
        await create_tables()
        logger.info("Database reset completed successfully")
        
    except Exception as e:
        logger.error("Failed to reset database", error=str(e))
        raise


# Database utilities
class DatabaseUtils:
    """
    Utility class for common database operations.
    """
    
    @staticmethod
    async def execute_raw_sql(sql: str, params: Optional[dict] = None) -> any:
        """
        Execute raw SQL query.
        """
        if not AsyncSessionLocal:
            raise RuntimeError("Database not initialized. Call init_db() first.")
        
        async with AsyncSessionLocal() as session:
            try:
                result = await session.execute(sql, params or {})
                await session.commit()
                return result
            except Exception as e:
                await session.rollback()
                logger.error("Raw SQL execution failed", sql=sql, error=str(e))
                raise
    
    @staticmethod
    async def get_table_count(table_name: str) -> int:
        """
        Get row count for a specific table.
        """
        sql = f"SELECT COUNT(*) FROM {table_name}"
        result = await DatabaseUtils.execute_raw_sql(sql)
        return result.scalar()
    
    @staticmethod
    async def vacuum_database() -> None:
        """
        Run VACUUM on the database to reclaim storage.
        """
        try:
            await DatabaseUtils.execute_raw_sql("VACUUM")
            logger.info("Database vacuum completed")
        except Exception as e:
            logger.error("Database vacuum failed", error=str(e))
            raise
    
    @staticmethod
    async def analyze_database() -> None:
        """
        Run ANALYZE on the database to update statistics.
        """
        try:
            await DatabaseUtils.execute_raw_sql("ANALYZE")
            logger.info("Database analyze completed")
        except Exception as e:
            logger.error("Database analyze failed", error=str(e))
            raise


# Export database utilities
__all__ = [
    "Base",
    "init_db",
    "close_db",
    "get_db",
    "get_db_session",
    "check_db_connection",
    "create_tables",
    "drop_tables",
    "reset_database",
    "DatabaseUtils",
]
