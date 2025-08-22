# AstraLearn AI - Backend

The FastAPI backend application for AstraLearn AI, a self-optimizing learning management system.

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 6+
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/astralearn-ai/ai-powered-learning-management-system.git
   cd ai-powered-learning-management-system/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**
   ```bash
   # Create PostgreSQL database
   createdb astralearn_ai
   
   # Run migrations
   alembic upgrade head
   ```

6. **Start the development server**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

7. **Access the API**
   - API: [http://localhost:8000](http://localhost:8000)
   - Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
   - Health check: [http://localhost:8000/health](http://localhost:8000/health)

## 🛠️ Development

### Available Scripts

- `uvicorn main:app --reload` - Start development server
- `pytest` - Run tests
- `pytest --cov=app` - Run tests with coverage
- `black .` - Format code
- `isort .` - Sort imports
- `flake8 .` - Lint code
- `mypy app` - Type checking
- `alembic revision --autogenerate -m "description"` - Create migration
- `alembic upgrade head` - Apply migrations
- `alembic downgrade -1` - Rollback migration

### Project Structure

```
app/
├── api/                    # API endpoints and routers
│   └── v1/                # API version 1
│       ├── api.py         # Main API router
│       └── endpoints/     # Individual endpoint modules
├── core/                  # Core application modules
│   ├── config.py          # Settings and configuration
│   ├── database.py        # Database setup and session management
│   ├── logging.py         # Structured logging configuration
│   └── middleware.py      # Custom middleware components
├── models/                # SQLAlchemy database models
├── schemas/               # Pydantic data validation schemas
├── services/              # Business logic and external services
│   ├── ai/                # AI service integrations
│   ├── auth/              # Authentication and authorization
│   ├── email/             # Email and notification services
│   └── storage/           # File storage and management
├── utils/                 # Utility functions and helpers
└── tests/                 # Test files and fixtures
```

### Key Technologies

- **FastAPI** - Modern, fast web framework
- **SQLAlchemy 2.0** - Async ORM with PostgreSQL
- **Pydantic** - Data validation and serialization
- **Alembic** - Database migrations
- **Redis** - Caching and session storage
- **LangChain** - AI model orchestration
- **JWT** - Authentication
- **WebSockets** - Real-time communication

### Database Setup

#### PostgreSQL Installation

**macOS (using Homebrew)**
```bash
brew install postgresql
brew services start postgresql
```

**Ubuntu/Debian**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

**Windows**
Download from [PostgreSQL official website](https://www.postgresql.org/download/windows/)

#### Database Configuration

1. **Create database**
   ```bash
   createdb astralearn_ai
   ```

2. **Install pgvector extension**
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

3. **Run migrations**
   ```bash
   alembic upgrade head
   ```

### Redis Setup

#### Redis Installation

**macOS (using Homebrew)**
```bash
brew install redis
brew services start redis
```

**Ubuntu/Debian**
```bash
sudo apt update
sudo apt install redis-server
sudo systemctl start redis-server
sudo systemctl enable redis-server
```

**Windows**
Download from [Redis official website](https://redis.io/download)

#### Redis Configuration

1. **Test Redis connection**
   ```bash
   redis-cli ping
   ```

2. **Configure Redis in .env**
   ```bash
   REDIS_URL=redis://localhost:6379
   ```

### API Development

#### Creating New Endpoints

1. **Create endpoint module**
   ```python
   # app/api/v1/endpoints/courses.py
   from fastapi import APIRouter, Depends, HTTPException
   from sqlalchemy.ext.asyncio import AsyncSession
   
   from app.core.database import get_db
   from app.schemas.course import CourseCreate, CourseResponse
   from app.services.course import CourseService
   
   router = APIRouter()
   
   @router.post("/", response_model=CourseResponse)
   async def create_course(
       course_data: CourseCreate,
       db: AsyncSession = Depends(get_db)
   ):
       course_service = CourseService(db)
       return await course_service.create_course(course_data)
   ```

2. **Add to main router**
   ```python
   # app/api/v1/api.py
   from app.api.v1.endpoints import courses
   
   api_router.include_router(courses.router, prefix="/courses", tags=["Courses"])
   ```

#### Database Models

```python
# app/models/course.py
from sqlalchemy import Column, String, Text, Integer, DateTime, Boolean
from sqlalchemy.sql import func
from app.core.database import Base

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    instructor_id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    status = Column(String, default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

#### Pydantic Schemas

```python
# app/schemas/course.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CourseBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None

class CourseCreate(CourseBase):
    instructor_id: str
    tenant_id: str

class CourseResponse(CourseBase):
    id: str
    instructor_id: str
    tenant_id: str
    status: str
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True
```

### Authentication

#### JWT Token Setup

1. **Generate secret key**
   ```python
   import secrets
   print(secrets.token_urlsafe(32))
   ```

2. **Configure in .env**
   ```bash
   SECRET_KEY=your-generated-secret-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

3. **Create authentication service**
   ```python
   # app/services/auth.py
   from datetime import datetime, timedelta
   from jose import JWTError, jwt
   from passlib.context import CryptContext
   
   pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
   
   class AuthService:
       def __init__(self, secret_key: str, algorithm: str):
           self.secret_key = secret_key
           self.algorithm = algorithm
       
       def create_access_token(self, data: dict, expires_delta: timedelta = None):
           to_encode = data.copy()
           if expires_delta:
               expire = datetime.utcnow() + expires_delta
           else:
               expire = datetime.utcnow() + timedelta(minutes=15)
           to_encode.update({"exp": expire})
           encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
           return encoded_jwt
   ```

### AI Integration

#### LangChain Setup

```python
# app/services/ai/llm_service.py
from langchain.llms import OpenAI
from langchain.chat_models import ChatOpenAI
from app.core.config import settings

class LLMService:
    def __init__(self):
        self.openai_llm = ChatOpenAI(
            model_name=settings.DEFAULT_AI_MODEL,
            temperature=settings.AI_TEMPERATURE,
            max_tokens=settings.AI_MAX_TOKENS,
            openai_api_key=settings.OPENAI_API_KEY
        )
    
    async def generate_lesson_content(self, topic: str, difficulty: str):
        prompt = f"Create a lesson about {topic} at {difficulty} level"
        response = await self.openai_llm.agenerate([prompt])
        return response.generations[0][0].text
```

### Testing

#### Unit Tests

```python
# app/tests/test_courses.py
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_course():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post(
            "/api/v1/courses/",
            json={
                "title": "Test Course",
                "description": "Test Description",
                "instructor_id": "test_instructor",
                "tenant_id": "test_tenant"
            }
        )
    assert response.status_code == 201
    assert response.json()["title"] == "Test Course"
```

#### Integration Tests

```python
# app/tests/integration/test_course_flow.py
import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.course import CourseService

@pytest.mark.asyncio
async def test_course_creation_flow():
    async for db in get_db():
        course_service = CourseService(db)
        
        # Create course
        course_data = CourseCreate(
            title="Integration Test Course",
            description="Test Description",
            instructor_id="test_instructor",
            tenant_id="test_tenant"
        )
        course = await course_service.create_course(course_data)
        
        # Verify course was created
        assert course.title == "Integration Test Course"
        assert course.instructor_id == "test_instructor"
        break
```

### Database Migrations

#### Creating Migrations

```bash
# Generate migration
alembic revision --autogenerate -m "Add course table"

# Apply migration
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

#### Migration Example

```python
# alembic/versions/001_add_course_table.py
"""Add course table

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

def upgrade():
    op.create_table(
        'courses',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('instructor_id', sa.String(), nullable=False),
        sa.Column('tenant_id', sa.String(), nullable=False),
        sa.Column('status', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_courses_id'), 'courses', ['id'], unique=False)

def downgrade():
    op.drop_index(op.f('ix_courses_id'), table_name='courses')
    op.drop_table('courses')
```

### Environment Variables

#### Required Variables

```bash
# Database
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/astralearn_ai

# Security
SECRET_KEY=your-super-secret-key-change-this-in-production

# Redis
REDIS_URL=redis://localhost:6379

# AI Services
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
```

#### Optional Variables

```bash
# File Storage
S3_BUCKET=astralearn-ai-files
S3_ACCESS_KEY=your-s3-access-key
S3_SECRET_KEY=your-s3-secret-key

# Email
SMTP_HOST=smtp.gmail.com
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Monitoring
SENTRY_DSN=your-sentry-dsn
```

### Deployment

#### Docker Deployment

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.11-slim
   
   WORKDIR /app
   
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   
   COPY . .
   
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

2. **Create docker-compose.yml**
   ```yaml
   version: '3.8'
   services:
     app:
       build: .
       ports:
         - "8000:8000"
       environment:
         - DATABASE_URL=postgresql+asyncpg://user:password@db:5432/astralearn_ai
         - REDIS_URL=redis://redis:6379
       depends_on:
         - db
         - redis
     
     db:
       image: postgres:15
       environment:
         - POSTGRES_DB=astralearn_ai
         - POSTGRES_USER=user
         - POSTGRES_PASSWORD=password
       volumes:
         - postgres_data:/var/lib/postgresql/data
     
     redis:
       image: redis:7-alpine
   
   volumes:
     postgres_data:
   ```

3. **Deploy**
   ```bash
   docker-compose up -d
   ```

#### Production Deployment

1. **Set up production environment**
   ```bash
   export ENVIRONMENT=production
   export DEBUG=false
   ```

2. **Run migrations**
   ```bash
   alembic upgrade head
   ```

3. **Start with Gunicorn**
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

### Monitoring and Logging

#### Structured Logging

```python
# app/core/logging.py
import structlog
from structlog.stdlib import LoggerFactory

structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()
```

#### Health Checks

```python
# app/api/v1/endpoints/health.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.health import HealthService

router = APIRouter()

@router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    health_service = HealthService(db)
    return await health_service.check_health()
```

### Troubleshooting

#### Common Issues

1. **Database connection errors**
   - Check PostgreSQL is running
   - Verify DATABASE_URL format
   - Ensure database exists

2. **Redis connection errors**
   - Check Redis is running
   - Verify REDIS_URL format
   - Test with redis-cli ping

3. **Import errors**
   - Activate virtual environment
   - Install dependencies: `pip install -r requirements.txt`
   - Check Python version (3.11+)

4. **Migration errors**
   - Check database schema
   - Verify migration files
   - Run `alembic current` to check status

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Run linting and type checking
6. Submit a pull request

### Support

- **Documentation**: [docs.astralearn.ai](https://docs.astralearn.ai)
- **Issues**: [GitHub Issues](https://github.com/astralearn-ai/ai-powered-learning-management-system/issues)
- **Discussions**: [GitHub Discussions](https://github.com/astralearn-ai/ai-powered-learning-management-system/discussions)

---

Built with ❤️ by the AstraLearn AI Team
