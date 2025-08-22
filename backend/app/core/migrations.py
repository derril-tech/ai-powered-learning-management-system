"""
Database migrations for AstraLearn AI.
"""

import asyncio
from datetime import datetime
from typing import List, Optional

from alembic import command
from alembic.config import Config
from alembic.script import ScriptDirectory
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.logging import get_logger

logger = get_logger(__name__)


class MigrationManager:
    """Database migration manager."""
    
    def __init__(self, alembic_cfg_path: str = "alembic.ini"):
        self.alembic_cfg = Config(alembic_cfg_path)
        self.script_dir = ScriptDirectory.from_config(self.alembic_cfg)
    
    async def get_current_revision(self, db: AsyncSession) -> Optional[str]:
        """Get current database revision."""
        try:
            result = await db.execute(text("SELECT version_num FROM alembic_version"))
            row = result.fetchone()
            return row[0] if row else None
        except Exception as e:
            logger.warning(f"Could not get current revision: {e}")
            return None
    
    async def get_latest_revision(self) -> str:
        """Get latest migration revision."""
        return self.script_dir.get_current_head()
    
    async def get_pending_migrations(self, db: AsyncSession) -> List[str]:
        """Get list of pending migrations."""
        current = await self.get_current_revision(db)
        latest = await self.get_latest_revision()
        
        if not current:
            return [latest]
        
        pending = []
        for revision in self.script_dir.walk_revisions():
            if revision.revision > current:
                pending.append(revision.revision)
        
        return sorted(pending)
    
    async def upgrade(self, target_revision: Optional[str] = None) -> bool:
        """Upgrade database to target revision."""
        try:
            if target_revision:
                command.upgrade(self.alembic_cfg, target_revision)
            else:
                command.upgrade(self.alembic_cfg, "head")
            
            logger.info(f"Database upgraded to revision: {target_revision or 'head'}")
            return True
        except Exception as e:
            logger.error(f"Failed to upgrade database: {e}")
            return False
    
    async def downgrade(self, target_revision: str) -> bool:
        """Downgrade database to target revision."""
        try:
            command.downgrade(self.alembic_cfg, target_revision)
            logger.info(f"Database downgraded to revision: {target_revision}")
            return True
        except Exception as e:
            logger.error(f"Failed to downgrade database: {e}")
            return False
    
    async def create_migration(self, message: str) -> Optional[str]:
        """Create a new migration."""
        try:
            command.revision(self.alembic_cfg, message=message, autogenerate=True)
            logger.info(f"Created migration: {message}")
            return True
        except Exception as e:
            logger.error(f"Failed to create migration: {e}")
            return False
    
    async def show_migrations(self, db: AsyncSession) -> dict:
        """Show migration status."""
        current = await self.get_current_revision(db)
        latest = await self.get_latest_revision()
        pending = await self.get_pending_migrations(db)
        
        return {
            "current_revision": current,
            "latest_revision": latest,
            "pending_migrations": pending,
            "is_up_to_date": current == latest if current else False
        }


class DatabaseInitializer:
    """Database initializer for first-time setup."""
    
    def __init__(self):
        self.logger = get_logger(__name__)
    
    async def initialize_database(self) -> bool:
        """Initialize database with all tables and initial data."""
        try:
            # Create all tables
            await self.create_tables()
            
            # Insert initial data
            await self.insert_initial_data()
            
            self.logger.info("Database initialized successfully")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize database: {e}")
            return False
    
    async def create_tables(self) -> None:
        """Create all database tables."""
        from app.core.database import engine
        from app.models import Base
        
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        
        self.logger.info("Database tables created")
    
    async def insert_initial_data(self) -> None:
        """Insert initial data into database."""
        from app.models import (
            User, UserProfile, UserRole, UserStatus,
            CourseCategory, Tenant, TenantSettings
        )
        from app.core.security import get_password_hash
        
        async for db in get_db():
            try:
                # Create default tenant
                default_tenant = Tenant(
                    name="AstraLearn AI",
                    slug="astralearn-ai",
                    email="admin@astralearn.ai",
                    status="active",
                    plan="enterprise"
                )
                db.add(default_tenant)
                await db.flush()
                
                # Create default tenant settings
                default_settings = TenantSettings(
                    tenant_id=default_tenant.id,
                    site_name="AstraLearn AI",
                    site_description="AI-Powered Learning Management System"
                )
                db.add(default_settings)
                
                # Create super admin user
                admin_user = User(
                    email="admin@astralearn.ai",
                    username="admin",
                    hashed_password=get_password_hash("admin123"),
                    role=UserRole.SUPER_ADMIN,
                    status=UserStatus.ACTIVE,
                    email_verified=True,
                    email_verified_at=datetime.utcnow()
                )
                db.add(admin_user)
                await db.flush()
                
                # Create admin profile
                admin_profile = UserProfile(
                    user_id=admin_user.id,
                    first_name="Super",
                    last_name="Admin",
                    display_name="Super Admin"
                )
                db.add(admin_profile)
                
                # Create default course categories
                categories = [
                    CourseCategory(name="Technology", slug="technology"),
                    CourseCategory(name="Business", slug="business"),
                    CourseCategory(name="Science", slug="science"),
                    CourseCategory(name="Arts", slug="arts"),
                    CourseCategory(name="Health", slug="health"),
                    CourseCategory(name="Education", slug="education")
                ]
                
                for category in categories:
                    db.add(category)
                
                await db.commit()
                self.logger.info("Initial data inserted successfully")
                
            except Exception as e:
                await db.rollback()
                self.logger.error(f"Failed to insert initial data: {e}")
                raise


async def run_migrations() -> None:
    """Run database migrations."""
    migration_manager = MigrationManager()
    
    async for db in get_db():
        try:
            # Check current status
            status = await migration_manager.show_migrations(db)
            
            if not status["is_up_to_date"]:
                logger.info("Running database migrations...")
                success = await migration_manager.upgrade()
                
                if success:
                    logger.info("Database migrations completed successfully")
                else:
                    logger.error("Database migrations failed")
            else:
                logger.info("Database is up to date")
                
        except Exception as e:
            logger.error(f"Error during migration: {e}")
        finally:
            break


async def initialize_database() -> None:
    """Initialize database for first-time setup."""
    initializer = DatabaseInitializer()
    success = await initializer.initialize_database()
    
    if success:
        logger.info("Database initialization completed")
    else:
        logger.error("Database initialization failed")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "migrate":
            asyncio.run(run_migrations())
        elif command == "init":
            asyncio.run(initialize_database())
        else:
            print("Usage: python migrations.py [migrate|init]")
    else:
        print("Usage: python migrations.py [migrate|init]")
