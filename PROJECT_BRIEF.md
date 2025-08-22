# THE PROJECT BRIEF #

# Project Name #
ai-powered-learning-management-system

# Product Description / Presentation #


ai-powered-learning-management-system

AstraLearn AI — The Self Optimizing Learning Management System
Tagline: Teach less admin. Learn more. An AI powered LMS that personalizes pathways, automates grading & feedback, and turns every interaction into actionable insight.
________________________________________
1) Executive Summary
AstraLearn AI is an enterprise grade, AI powered LMS built on a modern web stack and multi model orchestration (OpenAI + Claude via LangChain). It delivers adaptive learning paths, realtime analytics, and automated content operations for universities and corporate L&D. Designed for WCAG 2.1 AA accessibility, sub 2s interactions, and 10k+ concurrent learners.
Who it serves: Universities, K 12 districts (COPPA aware), professional cert providers, and corporate training teams.
Why now: Content volume is exploding while learner attention shrinks. Teams need automation for curation, assessment, and insight—without sacrificing pedagogy or privacy.
________________________________________
2) Product Presentation — What Makes AstraLearn AI Legendary
•	Adaptive Pathways: Auto generated, mastery based sequences tuned to learner goals, background, and pace.
•	AI Co Instructor: Generates lessons, quizzes, rubrics, and feedback; aligns to standards/competencies.
•	Realtime Learning Graph: Tracks prerequisite mastery and concept drift; flags at risk learners instantly.
•	Auto Ops for Instructors: One click course cloning, auto captioning/transcripts, item banking, versioned content.
•	Human in the Loop Controls: Approval queues, rubric overrides, explainable suggestions, bias checks.
•	Enterprise ready: SSO, SCIM, FERPA/GDPR controls, audit trails, multi tenant isolation.
________________________________________
3) Architecture Overview (Target Stack)
Frontend: Next.js 14 (App Router) • React 18 • TypeScript • Tailwind CSS • TanStack Query • Zustand • Zod • Playwright
Backend: FastAPI (async) • Python 3.11+ • SQLAlchemy 2.0 (async) • Pydantic v2 • Uvicorn/Gunicorn • JWT (rotating) • Celery/RQ + Redis • pgvector • LangChain • Structlog • OpenAPI/Swagger • WebSockets
Data: PostgreSQL 15+ • pgvector • Redis (cache, queues) • S3 compatible object store (assets)
Infra/DevOps: Vercel (FE) • Render (BE) • Terraform/IaC • GitHub Actions • Sentry/OTel • Feature flags
________________________________________
4) Frontend Architecture (Extensive)
•	App Shell & Routing
o	Next.js 14 App Router with server components for data heavy routes
o	Edge cached public pages; SSR for authenticated dashboards
o	Route groups per tenant/course: /[tenant]/courses/[courseId]
•	State & Data Fetching
o	TanStack Query for server state (stale while revalidate)
o	Zustand for ephemeral UI state; Context for theme/locale/auth
o	WebSocket client for live sessions (presence, polls, chat, proctoring)
•	Type Safety & Validation
o	Zod schemas mirrored with backend Pydantic models via codegen
o	Strict TypeScript (noImplicitAny, exactOptionalPropertyTypes)
•	UI & Theming
o	Tailwind CSS + CSS variables; light/dark/contrast (AAA text ratios)
o	Headless UI + Radix primitives; keyboard first patterns
o	Motion: Framer Motion for subtle micro interactions (prefers reduced motion respected)
•	Accessibility
o	WCAG 2.1 AA: focus traps, skip links, ARIA live regions, captions
o	Color contrast linting in CI
•	Internationalization
o	i18n routing; ICU message format; RTL support
•	Media
o	Next/Image for responsive assets; HLS video with VTT captions
•	Security
o	HttpOnly cookies for access tokens; CSRF double submit for fallbacks
o	CSP headers, Trusted Types; input sanitation (DOMPurify where needed)
•	Testing
o	Unit: Vitest; E2E: Playwright; a11y: axe core; perf budgets in CI
________________________________________
5) Backend Architecture (Extensive)
•	Core Services
o	FastAPI (ASGI) with async dependency injection; modular routers per domain (auth, courses, content, assess, gradebook, analytics, ai)
o	OpenAPI/Swagger with OAuth2 authorization code + PKCE
•	Auth & Tenanting
o	JWT access + rotating refresh tokens; short lived signed URLs
o	SSO: SAML 2.0 / OIDC; SCIM provisioning
o	Multi tenant isolation at schema level (tenant_id) + RLS policies
o	RBAC: roles (Owner, Admin, Instructor, TA, Learner, Observer) + granular permissions
•	Data & ORM
o	SQLAlchemy 2.0 AsyncEngine + Alembic migrations
o	Soft deletes, row versioning, optimistic concurrency control
o	pgvector embeddings for content, rubrics, Q&A, learner notes
•	Caching & Queues
o	Redis: request caching, rate limits, job queues (Celery/RQ), WebSocket presence
•	AI Orchestration
o	LangChain with model router (OpenAI/Claude) by task
o	Prompt templates with guardrails (regex/policy validators)
o	RAG: courseware + policy docs in pgvector; top k semantic retrieval
o	Evaluation harness: golden sets, BLEU/ROUGE for summaries, rubric scoring
o	Hallucination reduction: citations + confidence; auto escalate to human review
•	Realtime
o	WebSockets via FastAPI + Redis pub/sub (rooms: course, session, group)
o	Events: presence, whiteboard, polls, quizzes, breakout rooms
•	Content & Files
o	S3 presigned uploads; antivirus scan + MIME validation; transcription pipeline (Whisper) to VTT
o	Media processing workers (thumbnails, waveform, HLS packaging)
•	Observability
o	Structured logging (structlog), request IDs, OpenTelemetry traces/metrics
o	Sentry error capture; RED/USE dashboards; audit log tables
•	Security
o	CORS allow list per tenant; rate limiting (slowapi) + IP throttling
o	Input validation (Pydantic v2), JSON schema; secrets via env
o	At rest: AES 256 (KMS) for sensitive columns; in transit: TLS 1.2+
o	Compliance modes: FERPA/GDPR, COPPA flags; DPIA templates
•	Email/Notifications
o	Provider abstraction (SendGrid/Postmark/SES); templates + locales
o	Digest engine; user notification preferences; webhook handlers
•	Testing & QA
o	Pytest (unit/integration), Testcontainers for Postgres/Redis
o	Smoke tests post deploy; seed fixtures; chaos experiments (latency, failover)
________________________________________
6) Data Model (Core Tables)
•	tenants (id, name, domain, plan, settings_json)
•	users (id, tenant_id, role, name, email, locale, sso_id, mfa_enabled)
•	courses (id, tenant_id, code, title, term, metadata_json)
•	enrollments (id, user_id, course_id, role, status)
•	modules (id, course_id, seq, title, objectives_json)
•	lessons (id, module_id, title, body_md, assets[], status)
•	items (id, lesson_id, type[mcq/sa/essay/code], stem_text, answer_key_json)
•	submissions (id, item_id, user_id, payload_json, score, rubric_json)
•	grades (id, user_id, course_id, component, points, max_points)
•	embeddings (id, tenant_id, object_type, object_id, vec pgvector, meta)
•	events (id, tenant_id, user_id, course_id, type, ts, payload_json)
•	audits (id, actor_id, action, target, ts, ip, before, after)
________________________________________
7) AI Features & Guardrails
•	Generation: lessons, summaries, quizzes, rubrics, hints, feedback
•	Personalization: adaptive sequencing using mastery & time to complete
•	Support: AI tutor with retrieval from course corpus + citations
•	Explainability: rationale snippets; source links; confidence bands
•	Safety: policy filter (profanity, harassment, exam security), PII redaction for prompts, model fallbacks
________________________________________
8) Realtime Channels (WebSocket Topics)
•	presence:{courseId} — user join/leave, typing indicators
•	session:{courseId}:{lessonId} — live lecture sync, polls, timers
•	quiz:{courseId}:{quizId} — question broadcast, lock/unlock
•	support:{tenantId} — instructor office hours, TA queue
________________________________________
9) API Surface (Selected)
Auth
•	POST /api/auth/login | POST /api/auth/refresh | POST /api/auth/logout
•	GET /api/auth/me
Courses & Content
•	GET /api/courses POST /api/courses GET /api/courses/{id}
•	POST /api/courses/{id}/modules POST /lessons POST /items
Assessment
•	POST /api/items/{id}/submit GET /api/submissions/{id}
•	POST /api/gradebook/{courseId}/import GET /api/grades/{userId}
AI
•	POST /api/ai/generate/lesson
•	POST /api/ai/generate/quiz
•	POST /api/ai/feedback
•	POST /api/ai/tutor/query (RAG + citations)
Analytics
•	GET /api/analytics/course/{id}/heatmap
•	GET /api/analytics/learner/{id}/risk
Files
•	POST /api/files/presign POST /api/files/webhook
________________________________________
10) Environment Variables (Examples)
NEXT_PUBLIC_APP_URL=
API_BASE_URL=
JWT_SECRET=
JWT_REFRESH_SECRET=
POSTGRES_URL=
REDIS_URL=
S3_BUCKET=  S3_REGION=  S3_ACCESS_KEY=  S3_SECRET_KEY=
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
LANGCHAIN_TRACING_V2=true  LANGCHAIN_ENDPOINT=
SENTRY_DSN=
RATE_LIMIT_WINDOW=60  RATE_LIMIT_MAX=120
________________________________________
11) Delivery Scope (Deliverables)
1.	Next.js 14 frontend (TypeScript + Tailwind, WCAG AA)
2.	FastAPI backend (async), SQLAlchemy models, JWT auth
3.	PostgreSQL schema + pgvector index strategy
4.	AI integrations (OpenAI/Claude via LangChain)
5.	Realtime WebSockets for live sessions & quizzes
6.	S3 file pipeline (transcription, captions)
7.	Email/notification system (digest & transactional)
8.	CI/CD (GitHub Actions), IaC, monitoring & alerting
9.	OpenAPI docs + Storybook for core components
10.	Tests: >90% unit/integration, e2e flows
________________________________________
12) Success Criteria & SLOs
•	Performance: p95 API < 800ms; FE TTI < 2s; WS latency < 250ms
•	Reliability: 99.9% uptime; RPO 5 min; RTO 15 min
•	Quality: >90% test coverage; a11y score ≥ 95; Lighthouse ≥ 95
•	Learning Impact: +25% completion rate; −35% grading time; +20% quiz item bank reuse
________________________________________
13) Security & Compliance
•	FERPA/GDPR/COPPA aware data categories; DSR endpoints
•	Encryption in transit (TLS) & at rest (KMS + field level for PII)
•	RBAC + audit trails + anomaly alerts; exam integrity modes
•	Vendor due diligence: pen tests, SOC 2 Type II alignment
________________________________________
14) Implementation Guidelines
•	Modern React hooks & custom hooks; co located server actions where safe
•	FastAPI DI, Pydantic v2 validation, SQLAlchemy 2.0 (async/await)
•	Strict linting: ESLint/Prettier, mypy/ruff, pre commit + lint staged
•	Rate limiting, input validation, and comprehensive error handling
•	Feature flags for risky launches; blue/green deploys; canary AI models
________________________________________
15) Testing Strategy
•	Unit: TS/pytest coverage ≥90%
•	Contract: OpenAPI schema diff in CI; Pact for critical flows
•	E2E: Playwright user journeys (Instructor create course, Learner complete module, Admin export analytics)
•	Load: k6 for 10k concurrent learners; WS soak tests
•	AI Eval: golden datasets; regression benchmarks for prompts
________________________________________
16) Launch Plan
•	Phase 1 (Weeks 1 4): Core auth, course primitives, AI lesson gen (MVP)
•	Phase 2 (Weeks 5 8): Assessments, gradebook, RAG tutor, realtime sessions
•	Phase 3 (Weeks 9 12): Analytics, notifications, compliance hardening, scale tests
•	GA: SOC2 audit readiness; SSO/SCIM; success enablement
________________________________________
17) KPIs & Dashboards
•	Learner activation, weekly active learners, time to first lesson
•	Assignment turnaround time, AI assisted grading %, rubric alignment
•	Risk flag precision/recall, tutor helpfulness CSAT
•	Uptime, error rate, latency, cold start counts
________________________________________
18) Claude Optimized Prompts (Copy/Paste)
PROMPT 1 — PROJECT SETUP & ARCHITECTURE
"Create the complete project structure and architecture for this AI powered learning management application. Set up the Next.js 14 frontend with TypeScript and Tailwind CSS, FastAPI backend with SQLAlchemy and JWT authentication, PostgreSQL database schema with pgvector integration for learning data analysis, and deployment configuration for Vercel and Render. Include all necessary configuration files, environment variables, and project structure for educational automation."
PROMPT 2 — CORE BACKEND IMPLEMENTATION
"Implement the complete FastAPI backend with all core functionality for AI powered learning management. Create the database models using SQLAlchemy 2.0, implement JWT authentication, set up OpenAI and Claude API integrations with LangChain for learning optimization, create RESTful API endpoints for educational workflows, implement real time WebSocket connections for learning updates, and add comprehensive error handling and logging for educational security."
PROMPT 3 — FRONTEND COMPONENTS & UI
"Build the complete Next.js 14 frontend with TypeScript. Create all necessary React components for learning management interface, implement responsive design with Tailwind CSS optimized for educators and students, add dark/light mode support, implement real time updates for learning changes, create intuitive navigation and user flows for educational workflows, and ensure WCAG 2.1 AA accessibility compliance for learning management."
PROMPT 4 — AI INTEGRATION & FEATURES
"Implement all AI powered learning management features and integrations. Set up OpenAI GPT 4 and Claude API connections for intelligent learning analysis and content optimization, create learning processing and educational analysis functionality, implement file upload and processing with cloud storage for educational content, add email notification systems for educational updates, and ensure all AI features work seamlessly with the frontend and backend for optimal learning management experience."
PROMPT 5 — DEPLOYMENT & OPTIMIZATION
"Prepare the AI powered learning management application for production deployment. Configure Vercel deployment for the frontend, set up Render deployment for the backend, optimize performance for sub 2 second load times with learning data, implement comprehensive testing (unit, integration, e2e) for educational accuracy, add security best practices for educational data security, create API documentation with OpenAPI/Swagger, and ensure 99.9% uptime with proper monitoring and error handling for critical educational workflows."
________________________________________
19) Differentiators
•	Concept level RAG (embeddings at outcome/objective granularity) for precise tutoring
•	Assessment Intelligence (item difficulty calibration, discrimination index) for psychometrics aware quizzes
•	Explainable Personalization with instructor visible levers (rigor knobs, pacing windows)
________________________________________
20) Next Steps
1.	Confirm tenant SSO/SCIM requirements and compliance scope.
2.	Approve MVP module set (Courses, Lessons, Assessments, Tutor, Analytics).
3.	Kick off infra provisioning + CI/CD skeleton.
4.	Seed course corpus and golden datasets for AI evaluation.




FOLLOW THIS 8 STEP PLAN TO PREPARE THE INFRASTRUCTURE
-----------------------------------------------------

# 🚀 Claude Fullstack Repo Prep – Optimized 8 Step Plan

  
The goal: build an extensive frontend + backend scaffold so Claude Code only has to finish ~20% of the work.  
Each step must be **completed ** before advancing  (this is important).
IMPORTANT: YOU ARE BUILDING ONLY THE INFRASTRUCTURE OF THE APPLICATION NOT THE APPLICATION ITSELF !!!. FOLLOW THE STEPS IN NUMERICAL ORDER !!! starting from step 1.
You are doing the groundwork for the application, including setting up the folder structure, configuration files, and any necessary boilerplate code.
IMPORTANT: the checklist in each step has to be checked off 100% before moving to the next step. And always provide comments to your code blocks so that even a non-tech person can understand what you have done.

---

## STEP 1 — Build the Rich Infrastructure
Create a **deep scaffold** for both frontend and backend so Claude code can recognize the architecture immediately.

- Build a **frontend app shell** with routing, placeholder pages, components, and styling setup.  
- Build a **backend app shell** with API structure, health endpoint, and config in place.  
- Include `REPO_MAP.md`, `API_SPEC.md`, and a draft `CLAUDE.md` in the `docs/` folder.  (create the docs folder if it does not  already exist)
- Add **TODO markers and folder-level `_INSTRUCTIONS.md`** files so Claude knows exactly where to add logic.

**Deliverables**
- Frontend app shell with routing, placeholder pages, components, and styling setup  
- Backend app shell with API structure, health endpoint, and config  
- `docs/REPO_MAP.md`, `docs/API_SPEC.md` (stub), and draft `docs/CLAUDE.md`  
- TODO markers + folder-level `_INSTRUCTIONS.md` files  

**Checklist**
- [ ] Frontend scaffold built  
- [ ] Backend scaffold built 
- [ ] Docs folder created with drafts (`REPO_MAP.md`, `API_SPEC.md`, `CLAUDE.md`)  
- [ ] TODO markers and `_INSTRUCTIONS.md` stubs in place  

---

## STEP 2 — Enrich the Scaffold
If the repo looks shallow, enrich it so Claude needs fewer leaps of imagination.  

Add:
- Sample frontend routes and components (`/`, `/about`, `/dashboard`)  
- Domain model stubs and types/interfaces  
- Mock data + fixtures for UI flows  
- README files with quick run instructions for both frontend and backend  
- Instructions embedded in folders (e.g. `CLAUDE_TASK: …`)

**Deliverables**
- Sample routes and pages (`/`, `/about`, `/dashboard`)  
- Domain model stubs and type definitions  
- Mock data and fixtures for UI flows  
- README files for frontend and backend with run instructions  
- Folder-level instructions (`_INSTRUCTIONS.md`)  

**Checklist**
- [ ] At least 2–3 sample routes/pages exist  
- [ ] Domain types/interfaces stubbed out  
- [ ] Mock data + fixtures included  
- [ ] README_FRONTEND.md and README_BACKEND.md added  
- [ ] Each folder has `_INSTRUCTIONS.md` where relevant 

---

## STEP 3 — Audit for Alignment
Check that the scaffold actually matches the product brief, tech specs, and UX /UI goals.
Add additional UI/UX elements (if needed) to make the application visually appealing (and update the design requirements after that)

- Do navigation and pages reflect the product’s main flows?  
- Do API endpoints match the UI needs?  
- Is the chosen tech stack consistent (no unused or conflicting libraries)?  
- Is the UX direction reflected (design tokens, layout, component stubs)?

**Deliverables**
- Alignment review across Product ↔ UI/UX ↔ Tech  
- Identify any missing flows, mismatched libraries, or conflicting instructions  

**Checklist**
- [ ] Navigation structure matches product journeys  
- [ ] Components/pages map to required features  
- [ ] API endpoints cover MVP needs  
- [ ] No contradictory or unused technologies  

---

## STEP 4 — Document the Architecture
Now make the docs **Claude-ready**:

- **REPO_MAP.md**: Full repo breakdown with roles of each folder  
- **API_SPEC.md**: Endpoints, payloads, error handling  
- **CLAUDE.md**: Editing rules, coding conventions, AI collaboration guidelines  

These three files are the **context backbone** Claude will use to understand the repo.

**Deliverables**
- `REPO_MAP.md`: full repo breakdown with folder purposes  
- `API_SPEC.md`: endpoints, models, error conventions  
- `CLAUDE.md`: collaboration rules, editing boundaries  

**Checklist**
- [ ] REPO_MAP.md fully describes structure  
- [ ] API_SPEC.md covers all MVP endpoints and schemas  
- [ ] CLAUDE.md includes project overview, editing rules, examples  

---

## STEP 5 — Improve the Prompt
Enhance the prompt (in `docs/PROMPT_DECLARATION.md`) with details Claude needs:

- FE/BE boundaries and data contracts  
- UX guidelines (states, accessibility, interaction patterns)  
- Performance budgets (bundle size, API latency)  
- Security constraints (auth, rate limits, PII handling)  
- Testing expectations (unit, integration, end-to-end)

**Deliverables**
- FE/BE boundaries and contracts  
- UX guidelines (states, accessibility, patterns)  
- Performance budgets (bundle size, latency targets)  
- Security constraints (auth, PII, rate limits)  
- Testing expectations  

**Checklist**
- [ ] Prompt includes FE/BE division of responsibility  
- [ ] UX principles and design tokens specified  
- [ ] Performance/security/testing requirements added  
- [ ] Prompt is concrete and actionable for Claude  

---

## STEP 6 — Expert Audit of the Prompt
Now do a **meticulous audit** of the one-page prompt declaration.

- Add Frontend Architecture, Backend Architecture, Design requirements, Core Integrations, Success Criteria, Implementation Guidelines and Security & Compliance categories from this Project Brief to the prompt declaration.
- Remove inconsistencies, duplicates, or unused technologies  
- Ensure Tech Stack → Product → Scaffold alignment (no mismatches)  
- Add UI/UX details that make the product visually appealing and usable  
- Double-check frontend and backend folders are ready  
- Confirm editing boundaries are clear (what Claude can/can’t touch)  
- Make the declaration **battle-tested and handoff-ready**

**Deliverables**
- Remove inconsistencies/duplicates  
- Ensure stack ↔ product ↔ scaffold alignment  
- Add UI/UX and accessibility details  
- Clarify file boundaries (editable vs do-not-touch)  
- Confirm prompt uses Claude-friendly syntax  

**Checklist**
- [ ] No unused or contradictory tech remains  
- [ ] UI/UX directives are product-specific and sufficient  
- [ ] Editing boundaries explicitly defined  
- [ ] Prompt syntax uses clear, imperative instructions  

---

## STEP 7 — Bird’s-Eye Repo Review
Do a quick top-level scan for missing pieces:

- All folders contain either code or `_INSTRUCTIONS.md`  
- `.env.example` files exist for both frontend and backend  
- CI/CD config is present and not trivially broken  
- Run scripts (`npm run dev`, `uvicorn …`) work end-to-end  
- No orphan TODOs without clear ownership

**Deliverables**
- Verify all core files exist  
- Confirm environment, CI, and scripts work end-to-end  

**Checklist**
- [ ] Every folder has code or `_INSTRUCTIONS.md`  
- [ ] `.env.example` present for both frontend and backend  
- [ ] CI pipeline triggers and passes basic checks  
- [ ] Dev script (`scripts/dev.sh`) runs both FE and BE  

---

## STEP 8 — Finalize CLAUDE.md
This is where Claude gets its **onboarding pack**. Make sure `CLAUDE.md` includes:

- **Project Overview**: one-paragraph purpose, stack, goals, target users  
- **Folder & File Structure**: what’s editable vs do-not-touch  
- **Coding Conventions**: style guides, naming rules, commenting expectations  
- **AI Collaboration Rules**: response format, edit rules, ambiguity handling  
- **Editing Rules**: full-file vs patches, locked files  
- **Dependencies & Setup**: frameworks, services, env vars  
- **Workflow & Tools**: how to run locally, FE/BE boundary, deployment notes  
- **Contextual Knowledge**: product quirks, domain rules, business logic caveats  
- **Examples**: good vs bad AI answer

**Deliverables**
- Project overview (purpose, stack, goals, users)  
- Folder & file structure with editable vs do-not-touch  
- Coding conventions (style, naming, commenting)  
- AI collaboration rules (response style, edit rules, ambiguity handling)  
- Dependencies and setup instructions  
- Workflow, deployment notes, contextual knowledge  
- Good vs bad answer examples  
- Fill out all the missing information in the CLAUDE.md file

**Checklist**
- [ ] Project overview section filled in  
- [ ] File boundaries clearly defined  
- [ ] Coding/style conventions included  
- [ ] AI collaboration & editing rules written  
- [ ] Dependencies & env notes covered  
- [ ] Workflow & deployment info added  
- [ ] Contextual knowledge documented  
- [ ] Good vs bad examples included  
- [ ] CLAUDE.md file does not miss any important information

---

# ✅ Outcome
When this 8-step plan is followed:
- The repo is a **rich, opinionated scaffold** (80% done).  
- Docs give Claude **clear boundaries + context**.  
- The one-page prompt is **battle-tested** and aligned.  
- Claude Code can safely and efficiently generate the missing 20%.  












