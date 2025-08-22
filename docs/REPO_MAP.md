# AstraLearn AI - Repository Map

This document provides a comprehensive overview of the AstraLearn AI repository structure, explaining the purpose and organization of each folder and file.

## 📁 Root Directory Structure

```
ai-powered-learning-management-system/
├── frontend/                 # Next.js 14 frontend application
├── backend/                  # FastAPI backend application
├── docs/                     # Project documentation
├── PROJECT_BRIEF.md          # Complete project specifications
├── README.md                 # Main project readme
└── .gitignore               # Git ignore rules
```

## 🎨 Frontend (`frontend/`)

The Next.js 14 frontend application with TypeScript, Tailwind CSS, and modern React patterns.

### Core Structure
```
frontend/
├── src/
│   ├── app/                  # Next.js 14 App Router
│   │   ├── layout.tsx        # Root layout with providers
│   │   ├── page.tsx          # Landing page
│   │   └── globals.css       # Global styles and Tailwind
│   ├── components/           # Reusable React components
│   │   ├── ui/               # Base UI components (Button, Card, etc.)
│   │   ├── layout/           # Layout components (Header, Footer, etc.)
│   │   ├── providers/        # Context providers (Auth, Theme, etc.)
│   │   └── features/         # Feature-specific components
│   ├── lib/                  # Utility functions and configurations
│   │   └── utils.ts          # Common utility functions
│   ├── hooks/                # Custom React hooks
│   ├── types/                # TypeScript type definitions
│   ├── store/                # State management (Zustand)
│   ├── api/                  # API client and data fetching
│   └── styles/               # Additional styles and themes
├── public/                   # Static assets
├── package.json              # Dependencies and scripts
├── tailwind.config.js        # Tailwind CSS configuration
├── tsconfig.json             # TypeScript configuration
└── next.config.js            # Next.js configuration
```

### Key Frontend Features
- **Next.js 14 App Router**: Modern routing with server components
- **TypeScript**: Full type safety throughout the application
- **Tailwind CSS**: Utility-first CSS framework with custom design system
- **Radix UI**: Accessible, unstyled UI primitives
- **TanStack Query**: Server state management and caching
- **Zustand**: Lightweight client state management
- **Framer Motion**: Smooth animations and transitions
- **Lucide React**: Beautiful, customizable icons

## ⚙️ Backend (`backend/`)

The FastAPI backend application with async SQLAlchemy, AI integrations, and enterprise features.

### Core Structure
```
backend/
├── app/
│   ├── api/                  # API endpoints and routers
│   │   └── v1/               # API version 1
│   │       ├── api.py        # Main API router
│   │       └── endpoints/    # Individual endpoint modules
│   ├── core/                 # Core application modules
│   │   ├── config.py         # Settings and configuration
│   │   ├── database.py       # Database setup and session management
│   │   ├── logging.py        # Structured logging configuration
│   │   └── middleware.py     # Custom middleware components
│   ├── models/               # SQLAlchemy database models
│   ├── schemas/              # Pydantic data validation schemas
│   ├── services/             # Business logic and external services
│   │   ├── ai/               # AI service integrations
│   │   ├── auth/             # Authentication and authorization
│   │   ├── email/            # Email and notification services
│   │   └── storage/          # File storage and management
│   ├── utils/                # Utility functions and helpers
│   └── tests/                # Test files and fixtures
├── alembic/                  # Database migrations
├── requirements.txt          # Python dependencies
├── main.py                   # FastAPI application entry point
└── Dockerfile               # Container configuration
```

### Key Backend Features
- **FastAPI**: Modern, fast web framework with automatic API docs
- **SQLAlchemy 2.0**: Async ORM with PostgreSQL
- **pgvector**: Vector database for AI embeddings
- **Redis**: Caching, sessions, and job queues
- **LangChain**: AI model orchestration and RAG
- **JWT Authentication**: Secure token-based authentication
- **Structured Logging**: JSON logging with structlog
- **Rate Limiting**: API rate limiting with Redis
- **WebSockets**: Real-time communication
- **File Storage**: S3-compatible object storage

## 📚 Documentation (`docs/`)

Comprehensive documentation for developers, users, and stakeholders.

### Documentation Structure
```
docs/
├── REPO_MAP.md              # This file - repository structure guide
├── API_SPEC.md              # API documentation and specifications
├── CLAUDE.md                # AI collaboration guidelines
├── PROMPT_DECLARATION.md    # AI prompt specifications
├── DEPLOYMENT.md            # Deployment and infrastructure guide
├── DEVELOPMENT.md           # Development setup and guidelines
└── USER_GUIDE.md            # End-user documentation
```

## 🔧 Configuration Files

### Root Level
- **PROJECT_BRIEF.md**: Complete project specifications and requirements
- **README.md**: Project overview and quick start guide
- **.gitignore**: Git ignore patterns for both frontend and backend

### Frontend Configuration
- **package.json**: Node.js dependencies and scripts
- **tailwind.config.js**: Tailwind CSS with custom design tokens
- **tsconfig.json**: TypeScript configuration with strict settings
- **next.config.js**: Next.js configuration with optimizations

### Backend Configuration
- **requirements.txt**: Python dependencies with version pinning
- **main.py**: FastAPI application with middleware and routing
- **alembic.ini**: Database migration configuration

## 🏗️ Architecture Patterns

### Frontend Architecture
- **Component-Based**: Reusable, composable React components
- **Type-Safe**: Full TypeScript integration with strict settings
- **State Management**: TanStack Query for server state, Zustand for client state
- **Styling**: Tailwind CSS with custom design system and dark mode
- **Accessibility**: WCAG 2.1 AA compliance with Radix UI primitives
- **Performance**: Next.js optimizations, code splitting, and caching

### Backend Architecture
- **Layered Architecture**: Clear separation of concerns
- **Async-First**: Full async/await support throughout
- **Dependency Injection**: FastAPI dependency injection system
- **Multi-Tenant**: Tenant isolation and data separation
- **Event-Driven**: WebSocket support for real-time features
- **Microservices-Ready**: Modular design for future scaling

## 🔐 Security & Compliance

### Security Features
- **JWT Authentication**: Secure token-based authentication
- **Rate Limiting**: API rate limiting to prevent abuse
- **CORS**: Proper cross-origin resource sharing configuration
- **Security Headers**: Comprehensive security headers
- **Input Validation**: Pydantic validation for all inputs
- **SQL Injection Protection**: SQLAlchemy ORM protection

### Compliance Features
- **FERPA Compliance**: Educational data protection
- **GDPR Compliance**: European data protection
- **COPPA Compliance**: Children's online privacy protection
- **Audit Logging**: Comprehensive audit trails
- **Data Encryption**: Encryption at rest and in transit

## 🚀 Deployment & Infrastructure

### Frontend Deployment
- **Vercel**: Optimized Next.js deployment
- **Static Generation**: Pre-rendered pages for performance
- **CDN**: Global content delivery network
- **Environment Variables**: Secure configuration management

### Backend Deployment
- **Render**: Managed FastAPI deployment
- **PostgreSQL**: Managed database service
- **Redis**: Managed caching and session storage
- **S3**: Object storage for files and media
- **Monitoring**: Sentry for error tracking and performance

## 🧪 Testing Strategy

### Frontend Testing
- **Unit Tests**: Jest and React Testing Library
- **Integration Tests**: Component integration testing
- **E2E Tests**: Playwright for end-to-end testing
- **Accessibility Tests**: Automated accessibility testing
- **Visual Regression**: Storybook for component testing

### Backend Testing
- **Unit Tests**: pytest for unit testing
- **Integration Tests**: Database and API integration testing
- **Load Testing**: k6 for performance testing
- **Security Testing**: Automated security scanning
- **API Testing**: OpenAPI schema validation

## 📈 Monitoring & Observability

### Application Monitoring
- **Error Tracking**: Sentry for error monitoring
- **Performance Monitoring**: APM and metrics collection
- **Logging**: Structured JSON logging
- **Health Checks**: Comprehensive health check endpoints
- **Metrics**: Prometheus metrics for monitoring

### Business Metrics
- **User Analytics**: User behavior and engagement metrics
- **Learning Analytics**: Educational outcomes and progress
- **System Performance**: API response times and throughput
- **AI Performance**: Model accuracy and response times

## 🔄 Development Workflow

### Git Workflow
- **Feature Branches**: GitFlow-inspired branching strategy
- **Pull Requests**: Code review and quality gates
- **CI/CD**: Automated testing and deployment
- **Version Control**: Semantic versioning

### Code Quality
- **Linting**: ESLint and Prettier for frontend
- **Type Checking**: TypeScript strict mode
- **Code Formatting**: Black and isort for Python
- **Pre-commit Hooks**: Automated quality checks

## 📋 TODO and Future Enhancements

### Immediate TODOs
- [ ] Implement authentication endpoints
- [ ] Create database models and migrations
- [ ] Set up AI service integrations
- [ ] Implement file upload and storage
- [ ] Add WebSocket support for real-time features

### Future Enhancements
- [ ] Mobile app development
- [ ] Advanced analytics dashboard
- [ ] Machine learning model training
- [ ] Multi-language support
- [ ] Advanced assessment types

## 🤝 Contributing

### Development Setup
1. Clone the repository
2. Install frontend dependencies: `cd frontend && npm install`
3. Install backend dependencies: `cd backend && pip install -r requirements.txt`
4. Set up environment variables
5. Start development servers

### Code Standards
- Follow TypeScript strict mode
- Use Prettier for code formatting
- Write comprehensive tests
- Document all public APIs
- Follow accessibility guidelines

This repository map provides a comprehensive overview of the AstraLearn AI project structure. Each component is designed to work together to create a powerful, scalable, and user-friendly learning management system.
