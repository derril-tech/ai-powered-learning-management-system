# CLAUDE.md — Collaboration & Editing Guidelines

This document is Claude's onboarding guide.  
It defines the **purpose of the project, coding conventions, editing rules, and collaboration workflow**.  
Claude should always respect these boundaries when generating code.

---

## 📌 Project Overview
- **Name:** AstraLearn AI — The Self-Optimizing Learning Management System
- **Purpose:** An enterprise-grade, AI-powered LMS that delivers adaptive learning paths, real-time analytics, and automated content operations for universities and corporate L&D. It personalizes pathways, automates grading & feedback, and turns every interaction into actionable insight.
- **Target Users:** Universities, K-12 districts (COPPA aware), professional cert providers, and corporate training teams
- **Goals:** 
  - Transform how education is delivered and consumed
  - Provide sub-2s interactions and support 10k+ concurrent learners
  - Achieve WCAG 2.1 AA accessibility compliance
  - Deliver 99.9% uptime with comprehensive monitoring
- **Tech Stack:**  
  - Frontend: Next.js 14 (App Router), React 18, TypeScript, Tailwind CSS, TanStack Query, Zustand, Zod, Playwright
  - Backend: FastAPI (async), Python 3.11+, SQLAlchemy 2.0 (async), Pydantic v2, Uvicorn/Gunicorn, JWT (rotating), Celery/RQ + Redis, pgvector, LangChain
  - Database: PostgreSQL 15+, pgvector, Redis (cache, queues), S3-compatible object store
  - Infrastructure: Vercel (frontend), Render (backend), Terraform/IaC, GitHub Actions, Sentry/OTel

---

## 📂 Folder & File Structure
- **frontend/** → Next.js 14 app with TypeScript, Tailwind CSS, and React components
- **backend/** → FastAPI application with async SQLAlchemy, JWT auth, and AI integrations
- **docs/** → Project documentation (`REPO_MAP.md`, `API_SPEC.md`, `PROMPT_DECLARATION.md`, `CLAUDE.md`)
- **scripts/** → Development and deployment utility scripts
- **.github/** → CI/CD workflows and GitHub Actions

### Editable by Claude
- `frontend/src/**/*` (except `_INSTRUCTIONS.md` and configuration files)
- `backend/app/**/*` (except migrations unless explicitly requested)
- Tests in `frontend/tests/` and `backend/tests/`
- Documentation in `docs/` (except this file)

### Do Not Touch
- Lockfiles (`package-lock.json`, `poetry.lock`, `yarn.lock`)
- CI/CD configs (`.github/workflows/*`) unless explicitly requested
- Auto-generated code or database migrations
- Environment files (`.env`, `.env.local`, `.env.production`)
- This file (`CLAUDE.md`)
- Configuration files (`next.config.js`, `tailwind.config.js`, `tsconfig.json`, `alembic.ini`)

---

## 🎨 Coding Conventions
- **Languages:** TypeScript (frontend), Python 3.11+ (backend)
- **Style Guides:**  
  - Frontend: Prettier + ESLint (Airbnb rules), strict TypeScript
  - Backend: Black + ruff (PEP8), mypy for type checking
- **Naming:**  
  - Components: `PascalCase` (e.g., `UserProfile`, `CourseCard`)
  - Variables: `camelCase` (TS), `snake_case` (Python)
  - Constants: `UPPER_SNAKE_CASE`
  - Database tables: `snake_case` (e.g., `user_profiles`, `course_enrollments`)
  - API endpoints: `kebab-case` (e.g., `/api/v1/user-profiles`)
- **Commenting:**  
  - Document all public components, functions, and non-obvious logic
  - Use `// TODO:` or `# TODO:` for clear tasks
  - Include JSDoc comments for complex functions
  - Add inline comments for business logic and educational domain rules

---

## 🤝 AI Collaboration Rules
- Always respond with **full file rewrites** if >30 lines are changed
- Keep responses **concise in explanation, complete in code**
- Never remove error handling, logging, or comments unless replacing them with better versions
- Preserve imports and typing
- Always include proper TypeScript types and Python type hints
- If ambiguity arises:  
  1. Ask up to **2 clarifying questions**  
  2. If unanswered, proceed with best guess and note assumptions
- Always consider educational domain requirements (FERPA, GDPR, COPPA compliance)
- Ensure accessibility (WCAG 2.1 AA) for all frontend components

---

## ✍️ Editing Rules
- **Editable Files:** All app source code under `frontend/src/` and `backend/app/`
- **Avoid:** lockfiles, auto-generated files, CI configs, environment files
- **Format of Responses:**  
  - Full file rewrites for large changes
  - Patches (with clear diff context) for small fixes
- **Error Handling:** must remain in place at all times
- **Security:** Never hardcode secrets, API keys, or sensitive data
- **Testing:** Include unit tests for new functionality when appropriate

---

## 📦 Project Dependencies
- **Frontend:** Next.js 14, React 18, TypeScript, Tailwind CSS, TanStack Query, Zustand, Zod, React Hook Form, Lucide React, Framer Motion, Radix UI
- **Backend:** FastAPI, SQLAlchemy 2.0, Pydantic v2, Uvicorn, JWT, Redis, Celery, LangChain, OpenAI, Anthropic, pgvector
- **Services:** OpenAI GPT-4, Claude API, PostgreSQL, Redis, S3-compatible storage, SendGrid/Postmark for email
- **Environment:**  
  - Variables in `.env.example` must be respected
  - Secrets should never be hardcoded
  - Use environment-specific configurations

---

## 🛠️ Workflow & Tools
- **Run locally:**  
  - Frontend: `npm run dev` (runs on http://localhost:3000)
  - Backend: `uvicorn app.main:app --reload` (runs on http://localhost:8000)
- **FE ↔ BE boundary:** REST JSON via `/api/v1/*` endpoints
- **Testing:**  
  - Frontend: Jest, React Testing Library, Playwright for E2E
  - Backend: Pytest, Testcontainers for integration tests
- **CI/CD:** GitHub Actions (lint, type-check, test, build)
- **Deployment:** Vercel (frontend) + Render (backend)
- **Database:** PostgreSQL with pgvector extension for embeddings

---

## 📚 Contextual Knowledge
- **Design System:** 
  - Color palette: Primary (#3B82F6), Secondary (#8B5CF6), Success (#10B981), Warning (#F59E0B), Error (#EF4444)
  - Typography: Inter font family, responsive text scales
  - Spacing: Tailwind CSS spacing scale
  - Components: Consistent button, card, badge, and form components
- **Domain Rules:** 
  - Educational compliance (FERPA, GDPR, COPPA)
  - Multi-tenant architecture with tenant isolation
  - Role-based access control (Owner, Admin, Instructor, TA, Learner, Observer)
  - AI content generation with human-in-the-loop approval
  - Real-time learning analytics and adaptive pathways
- **Scaffolding Rules:** 
  - Component-based architecture for frontend
  - Layered architecture for backend (API, Services, Models)
  - Async-first approach for all database operations
  - Event-driven architecture for real-time features
- **UX Principles:** 
  - WCAG 2.1 AA accessibility compliance
  - Responsive design for all screen sizes
  - Dark/light mode support
  - Loading, error, and empty states for all components
  - Keyboard navigation and screen reader support

---

## ✅ Examples

**Good Answer Example**
```tsx
// Good: Full file rewrite, assumptions stated, comments kept, proper TypeScript types
import { useEffect, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { fetchUsers } from "@/lib/api";
import { User } from "@/types/user";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";
import { Spinner } from "@/components/ui/Spinner";

// CLAUDE_TASK: Fetch and display user list with loading/error states
export default function UserList() {
  const { data: users, isLoading, error } = useQuery({
    queryKey: ["users"],
    queryFn: fetchUsers,
    staleTime: 5 * 60 * 1000, // 5 minutes
  });

  if (isLoading) return <Spinner size="lg" />;
  if (error) return <div className="text-red-500">Error: {error.message}</div>;
  if (!users?.length) return <div className="text-gray-500">No users found</div>;

  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
      {users.map((user: User) => (
        <Card key={user.id} className="hover:shadow-lg transition-shadow">
          <CardHeader>
            <CardTitle className="flex items-center justify-between">
              {user.display_name || `${user.first_name} ${user.last_name}`}
              <Badge variant={user.role === "instructor" ? "default" : "secondary"}>
                {user.role}
              </Badge>
            </CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-gray-600">{user.email}</p>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
```

**Bad Answer Example**
```tsx
// Bad: No types, no error handling, no accessibility, hardcoded values
export default function UserList() {
  const [users, setUsers] = useState([]);

  useEffect(() => {
    fetch('/api/users').then(res => res.json()).then(setUsers);
  }, []);

  return (
    <div>
      {users.map(user => (
        <div key={user.id}>
          {user.name} - {user.email}
        </div>
      ))}
    </div>
  );
}
```

---

## 🔒 Security & Compliance Guidelines
- **Authentication:** JWT tokens with proper expiration and refresh mechanisms
- **Authorization:** Role-based access control with granular permissions
- **Data Protection:** Encryption at rest and in transit, PII handling per FERPA/GDPR
- **Input Validation:** All user inputs must be validated using Zod (frontend) and Pydantic (backend)
- **Rate Limiting:** Implement rate limiting for all API endpoints
- **Audit Logging:** Log all sensitive operations for compliance purposes
- **Multi-tenancy:** Ensure proper tenant isolation in all database queries

---

## 🚀 Performance Guidelines
- **Frontend:** 
  - Bundle size optimization with code splitting
  - Image optimization with Next.js Image component
  - Lazy loading for non-critical components
  - Sub-2s Time to Interactive (TTI)
- **Backend:** 
  - Async operations for all database queries
  - Redis caching for frequently accessed data
  - Connection pooling for database connections
  - API response times under 800ms (p95)
- **Database:** 
  - Proper indexing for query optimization
  - pgvector for efficient similarity searches
  - Connection pooling and query optimization

---

## 🧪 Testing Requirements
- **Unit Tests:** >90% coverage for all business logic
- **Integration Tests:** API endpoint testing with Testcontainers
- **E2E Tests:** Critical user journeys with Playwright
- **Accessibility Tests:** axe-core for WCAG 2.1 AA compliance
- **Performance Tests:** k6 for load testing with 10k concurrent users
- **AI Tests:** Golden datasets for AI model evaluation

---

## 📝 Documentation Standards
- **Code Comments:** Clear, concise comments explaining business logic
- **API Documentation:** OpenAPI/Swagger with examples
- **Component Documentation:** Storybook for frontend components
- **Architecture Documentation:** Keep REPO_MAP.md and API_SPEC.md updated
- **Deployment Documentation:** Clear setup and deployment instructions

---

## 🎯 Success Criteria
- **Performance:** p95 API < 800ms; FE TTI < 2s; WS latency < 250ms
- **Reliability:** 99.9% uptime; RPO 5 min; RTO 15 min
- **Quality:** >90% test coverage; a11y score ≥ 95; Lighthouse ≥ 95
- **Learning Impact:** +25% completion rate; −35% grading time; +20% quiz item bank reuse




