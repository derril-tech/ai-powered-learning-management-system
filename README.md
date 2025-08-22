# AstraLearn AI - Self Optimizing Learning Management System

> **Teach less admin. Learn more.** An AI powered LMS that personalizes pathways, automates grading & feedback, and turns every interaction into actionable insight.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Node.js 18+](https://img.shields.io/badge/node.js-18+-green.svg)](https://nodejs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-red.svg)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14+-black.svg)](https://nextjs.org/)

## 🌟 Overview

AstraLearn AI is an enterprise-grade, AI-powered learning management system built for the modern educational landscape. It combines cutting-edge AI technology with intuitive design to deliver personalized learning experiences, automated assessment, and comprehensive analytics.

### Key Features

- 🤖 **AI Co-Instructor**: Generates lessons, quizzes, rubrics, and feedback
- 🧠 **Adaptive Pathways**: Auto-generated, mastery-based learning sequences
- 📊 **Real-time Analytics**: Comprehensive learning insights and progress tracking
- 🔄 **Automated Operations**: One-click course cloning, auto captioning, item banking
- 🛡️ **Enterprise Ready**: SSO, SCIM, FERPA/GDPR controls, audit trails
- 🌐 **Real-time Collaboration**: Live sessions, polls, breakout rooms
- 📱 **Responsive Design**: Works seamlessly across all devices
- ♿ **Accessibility**: WCAG 2.1 AA compliant

## 🏗️ Architecture

### Tech Stack

**Frontend**
- Next.js 14 (App Router)
- React 18 with TypeScript
- Tailwind CSS + Radix UI
- TanStack Query + Zustand
- Framer Motion

**Backend**
- FastAPI (async)
- SQLAlchemy 2.0 + PostgreSQL
- Redis (caching & sessions)
- LangChain (AI orchestration)
- WebSockets (real-time)

**Infrastructure**
- Vercel (frontend deployment)
- Render (backend deployment)
- PostgreSQL (database)
- Redis (caching)
- S3 (file storage)

## 🚀 Quick Start

### Prerequisites

- **Node.js 18+** and **npm/yarn**
- **Python 3.11+** and **pip**
- **PostgreSQL 15+**
- **Redis 6+**
- **Git**

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/astralearn-ai/ai-powered-learning-management-system.git
   cd ai-powered-learning-management-system
   ```

2. **Set up the backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp env.example .env
   # Edit .env with your configuration
   ```

3. **Set up the frontend**
   ```bash
   cd ../frontend
   npm install
   cp env.example .env.local
   # Edit .env.local with your configuration
   ```

4. **Set up the database**
   ```bash
   # Create PostgreSQL database
   createdb astralearn_ai
   
   # Install pgvector extension
   psql astralearn_ai -c "CREATE EXTENSION IF NOT EXISTS vector;"
   
   # Run migrations (from backend directory)
   cd ../backend
   alembic upgrade head
   ```

5. **Start the development servers**

   **Terminal 1 - Backend:**
   ```bash
   cd backend
   source venv/bin/activate
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

   **Terminal 2 - Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

6. **Access the application**
   - Frontend: [http://localhost:3000](http://localhost:3000)
   - Backend API: [http://localhost:8000](http://localhost:8000)
   - API Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)

## 📁 Project Structure

```
ai-powered-learning-management-system/
├── frontend/                 # Next.js 14 frontend application
│   ├── src/
│   │   ├── app/             # App Router pages
│   │   ├── components/      # React components
│   │   ├── lib/             # Utilities and configurations
│   │   └── ...
│   ├── package.json
│   └── README.md
├── backend/                  # FastAPI backend application
│   ├── app/
│   │   ├── api/             # API endpoints
│   │   ├── core/            # Core modules
│   │   ├── models/          # Database models
│   │   ├── services/        # Business logic
│   │   └── ...
│   ├── requirements.txt
│   └── README.md
├── docs/                     # Project documentation
│   ├── REPO_MAP.md          # Repository structure guide
│   ├── API_SPEC.md          # API specifications
│   ├── CLAUDE.md            # AI collaboration guidelines
│   └── ...
├── PROJECT_BRIEF.md          # Complete project specifications
└── README.md                 # This file
```

## 🔧 Configuration

### Environment Variables

**Backend (.env)**
```bash
# Required
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/astralearn_ai
SECRET_KEY=your-super-secret-key
REDIS_URL=redis://localhost:6379

# AI Services
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key

# Optional
S3_BUCKET=astralearn-ai-files
S3_ACCESS_KEY=your-s3-access-key
S3_SECRET_KEY=your-s3-secret-key
```

**Frontend (.env.local)**
```bash
# Required
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_URL=http://localhost:3000

# Optional
NEXT_PUBLIC_SENTRY_DSN=your-sentry-dsn
NEXT_PUBLIC_GOOGLE_ANALYTICS_ID=your-ga-id
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest                    # Run all tests
pytest --cov=app         # Run with coverage
pytest tests/unit/       # Run unit tests only
pytest tests/integration/ # Run integration tests only
```

### Frontend Tests
```bash
cd frontend
npm test                 # Run unit tests
npm run test:watch       # Run tests in watch mode
npm run test:e2e         # Run end-to-end tests
npm run storybook        # Start Storybook
```

## 🚀 Deployment

### Production Deployment

1. **Set up production environment variables**
2. **Deploy backend to Render**
3. **Deploy frontend to Vercel**
4. **Set up monitoring and logging**

### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Or build individually
docker build -t astralearn-backend ./backend
docker build -t astralearn-frontend ./frontend
```

## 📊 Performance

### Benchmarks

- **API Response Time**: < 800ms (p95)
- **Frontend Load Time**: < 2s (TTI)
- **WebSocket Latency**: < 250ms
- **Database Queries**: < 100ms (average)

### Monitoring

- **Error Tracking**: Sentry integration
- **Performance Monitoring**: Custom metrics
- **Health Checks**: Comprehensive health endpoints
- **Logging**: Structured JSON logging

## 🔐 Security & Compliance

### Security Features

- JWT authentication with refresh tokens
- Rate limiting and DDoS protection
- Input validation and sanitization
- SQL injection protection
- XSS and CSRF protection
- Security headers and CSP

### Compliance

- **FERPA**: Educational data protection
- **GDPR**: European data protection
- **COPPA**: Children's online privacy
- **SOC 2 Type II**: Security compliance
- **Audit Trails**: Comprehensive logging

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Standards

- **TypeScript**: Strict mode enabled
- **Python**: Black formatting, mypy type checking
- **Testing**: >90% coverage required
- **Documentation**: Comprehensive docstrings
- **Accessibility**: WCAG 2.1 AA compliance

## 📚 Documentation

- **[Repository Map](docs/REPO_MAP.md)** - Complete project structure guide
- **[API Specification](docs/API_SPEC.md)** - Comprehensive API documentation
- **[Frontend Guide](frontend/README.md)** - Frontend development guide
- **[Backend Guide](backend/README.md)** - Backend development guide
- **[Project Brief](PROJECT_BRIEF.md)** - Complete project specifications

## 🆘 Support

### Getting Help

- **Documentation**: [docs.astralearn.ai](https://docs.astralearn.ai)
- **Issues**: [GitHub Issues](https://github.com/astralearn-ai/ai-powered-learning-management-system/issues)
- **Discussions**: [GitHub Discussions](https://github.com/astralearn-ai/ai-powered-learning-management-system/discussions)
- **Email**: support@astralearn.ai

### Community

- **Discord**: [Join our community](https://discord.gg/astralearn)
- **Twitter**: [@astralearn_ai](https://twitter.com/astralearn_ai)
- **LinkedIn**: [AstraLearn AI](https://linkedin.com/company/astralearn-ai)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for GPT models
- **Anthropic** for Claude models
- **Vercel** for frontend hosting
- **Render** for backend hosting
- **PostgreSQL** for the database
- **Redis** for caching
- **The open source community** for amazing tools and libraries

## 🏆 Roadmap

### Phase 1 (Current)
- ✅ Core LMS functionality
- ✅ AI-powered content generation
- ✅ Real-time collaboration
- ✅ Basic analytics

### Phase 2 (Q2 2024)
- 🔄 Advanced AI features
- 🔄 Mobile app development
- 🔄 Advanced analytics
- 🔄 SSO integration

### Phase 3 (Q3 2024)
- 📋 Machine learning model training
- 📋 Advanced assessment types
- 📋 Multi-language support
- 📋 Enterprise features

### Phase 4 (Q4 2024)
- 📋 AI-powered tutoring
- 📋 Predictive analytics
- 📋 Advanced integrations
- 📋 Global expansion

---

**Built with ❤️ by the AstraLearn AI Team**

*Empowering education through intelligent technology*