# AstraLearn AI - API Specification

This document provides comprehensive API specifications for the AstraLearn AI learning management system.

## 📋 Table of Contents

1. [Overview](#overview)
2. [Authentication](#authentication)
3. [Base URL and Versioning](#base-url-and-versioning)
4. [Common Patterns](#common-patterns)
5. [Error Handling](#error-handling)
6. [Endpoints](#endpoints)
7. [Data Models](#data-models)
8. [WebSocket API](#websocket-api)
9. [Rate Limiting](#rate-limiting)
10. [Examples](#examples)

## 🌟 Overview

The AstraLearn AI API is a RESTful API built with FastAPI that provides comprehensive functionality for learning management, AI-powered features, and real-time interactions.

### Key Features
- **RESTful Design**: Standard HTTP methods and status codes
- **OpenAPI Documentation**: Auto-generated interactive documentation
- **JWT Authentication**: Secure token-based authentication
- **Real-time WebSockets**: Live updates and interactions
- **Rate Limiting**: API rate limiting for security
- **Multi-tenant Support**: Tenant isolation and data separation

## 🔐 Authentication

### JWT Token Authentication

All API endpoints (except public ones) require authentication using JWT tokens.

#### Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

#### Response
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 1800,
  "user": {
    "id": "user_123",
    "email": "user@example.com",
    "name": "John Doe",
    "role": "instructor"
  }
}
```

#### Using Tokens
Include the access token in the Authorization header:
```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Refresh Token
```http
POST /api/v1/auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

## 🌐 Base URL and Versioning

### Base URL
- **Development**: `http://localhost:8000`
- **Staging**: `https://api-staging.astralearn.ai`
- **Production**: `https://api.astralearn.ai`

### API Versioning
All endpoints are versioned using URL path versioning:
- Current version: `/api/v1/`
- Future versions: `/api/v2/`, `/api/v3/`, etc.

## 🔄 Common Patterns

### Pagination
All list endpoints support pagination:

```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 150,
    "total_pages": 8,
    "has_next": true,
    "has_prev": false
  }
}
```

### Filtering
Support for filtering using query parameters:
```http
GET /api/v1/courses?status=active&category=programming&instructor_id=123
```

### Sorting
Support for sorting using query parameters:
```http
GET /api/v1/courses?sort=created_at&order=desc
```

### Search
Full-text search support:
```http
GET /api/v1/courses?search=python programming
```

## ❌ Error Handling

### Error Response Format
All errors follow a consistent format:

```json
{
  "error": {
    "type": "validation_error",
    "code": 422,
    "message": "Validation failed",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ],
    "request_id": "req_123456789"
  }
}
```

### Common Error Codes
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `422` - Validation Error
- `429` - Rate Limit Exceeded
- `500` - Internal Server Error

## 📡 Endpoints

### Authentication Endpoints

#### POST /api/v1/auth/login
User login with email and password.

#### POST /api/v1/auth/refresh
Refresh access token using refresh token.

#### POST /api/v1/auth/logout
Logout and invalidate tokens.

#### GET /api/v1/auth/me
Get current user information.

### User Management Endpoints

#### GET /api/v1/users
List users with pagination and filtering.

#### POST /api/v1/users
Create a new user.

#### GET /api/v1/users/{user_id}
Get user details.

#### PUT /api/v1/users/{user_id}
Update user information.

#### DELETE /api/v1/users/{user_id}
Delete user (soft delete).

### Course Management Endpoints

#### GET /api/v1/courses
List courses with pagination, filtering, and search.

#### POST /api/v1/courses
Create a new course.

#### GET /api/v1/courses/{course_id}
Get course details.

#### PUT /api/v1/courses/{course_id}
Update course information.

#### DELETE /api/v1/courses/{course_id}
Delete course (soft delete).

#### POST /api/v1/courses/{course_id}/enroll
Enroll user in course.

#### GET /api/v1/courses/{course_id}/students
List enrolled students.

### Lesson Management Endpoints

#### GET /api/v1/courses/{course_id}/lessons
List lessons in a course.

#### POST /api/v1/courses/{course_id}/lessons
Create a new lesson.

#### GET /api/v1/lessons/{lesson_id}
Get lesson details.

#### PUT /api/v1/lessons/{lesson_id}
Update lesson information.

#### DELETE /api/v1/lessons/{lesson_id}
Delete lesson.

### Assessment Endpoints

#### GET /api/v1/courses/{course_id}/assessments
List assessments in a course.

#### POST /api/v1/courses/{course_id}/assessments
Create a new assessment.

#### GET /api/v1/assessments/{assessment_id}
Get assessment details.

#### POST /api/v1/assessments/{assessment_id}/submit
Submit assessment answers.

#### GET /api/v1/assessments/{assessment_id}/results
Get assessment results.

### AI Features Endpoints

#### POST /api/v1/ai/generate/lesson
Generate lesson content using AI.

#### POST /api/v1/ai/generate/quiz
Generate quiz questions using AI.

#### POST /api/v1/ai/feedback
Generate feedback for student work.

#### POST /api/v1/ai/tutor/query
Ask AI tutor a question.

#### POST /api/v1/ai/analyze/progress
Analyze student learning progress.

### Analytics Endpoints

#### GET /api/v1/analytics/course/{course_id}/overview
Get course analytics overview.

#### GET /api/v1/analytics/course/{course_id}/students
Get student performance analytics.

#### GET /api/v1/analytics/student/{student_id}/progress
Get individual student progress.

#### GET /api/v1/analytics/engagement
Get engagement metrics.

### File Management Endpoints

#### POST /api/v1/files/upload
Upload a file.

#### GET /api/v1/files/{file_id}
Get file information.

#### DELETE /api/v1/files/{file_id}
Delete a file.

#### POST /api/v1/files/{file_id}/transcribe
Transcribe audio/video file.

### Notification Endpoints

#### GET /api/v1/notifications
List user notifications.

#### POST /api/v1/notifications
Create a notification.

#### PUT /api/v1/notifications/{notification_id}/read
Mark notification as read.

## 📊 Data Models

### User Model
```json
{
  "id": "user_123",
  "email": "user@example.com",
  "name": "John Doe",
  "role": "instructor",
  "tenant_id": "tenant_456",
  "avatar_url": "https://example.com/avatar.jpg",
  "preferences": {
    "language": "en",
    "timezone": "UTC",
    "notifications": {
      "email": true,
      "push": false
    }
  },
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### Course Model
```json
{
  "id": "course_123",
  "title": "Introduction to Python Programming",
  "description": "Learn Python programming from scratch",
  "instructor_id": "user_123",
  "tenant_id": "tenant_456",
  "status": "active",
  "category": "programming",
  "difficulty": "beginner",
  "duration_hours": 40,
  "max_students": 100,
  "enrollment_count": 45,
  "rating": 4.8,
  "tags": ["python", "programming", "beginner"],
  "settings": {
    "allow_self_enrollment": true,
    "require_approval": false,
    "completion_criteria": "all_lessons"
  },
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### Lesson Model
```json
{
  "id": "lesson_123",
  "course_id": "course_123",
  "title": "Variables and Data Types",
  "content": "In this lesson, we'll learn about...",
  "type": "video",
  "duration_minutes": 30,
  "order": 1,
  "prerequisites": [],
  "learning_objectives": [
    "Understand Python variables",
    "Learn basic data types"
  ],
  "resources": [
    {
      "type": "video",
      "url": "https://example.com/video.mp4",
      "duration": 1800
    },
    {
      "type": "document",
      "url": "https://example.com/notes.pdf"
    }
  ],
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### Assessment Model
```json
{
  "id": "assessment_123",
  "course_id": "course_123",
  "title": "Python Basics Quiz",
  "description": "Test your knowledge of Python fundamentals",
  "type": "quiz",
  "time_limit_minutes": 30,
  "passing_score": 70,
  "questions": [
    {
      "id": "q1",
      "type": "multiple_choice",
      "question": "What is the correct way to declare a variable in Python?",
      "options": [
        "var x = 5",
        "x = 5",
        "let x = 5",
        "const x = 5"
      ],
      "correct_answer": 1,
      "points": 10
    }
  ],
  "settings": {
    "allow_retake": true,
    "show_results": true,
    "randomize_questions": false
  },
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

## 🔌 WebSocket API

### Connection
Connect to WebSocket endpoint:
```
wss://api.astralearn.ai/ws
```

### Authentication
Send authentication message after connection:
```json
{
  "type": "auth",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### Message Types

#### Join Room
```json
{
  "type": "join_room",
  "room": "course_123"
}
```

#### Leave Room
```json
{
  "type": "leave_room",
  "room": "course_123"
}
```

#### Send Message
```json
{
  "type": "message",
  "room": "course_123",
  "content": "Hello everyone!",
  "message_type": "chat"
}
```

#### Typing Indicator
```json
{
  "type": "typing",
  "room": "course_123",
  "is_typing": true
}
```

### Event Types

#### User Joined
```json
{
  "type": "user_joined",
  "user": {
    "id": "user_123",
    "name": "John Doe"
  },
  "room": "course_123"
}
```

#### New Message
```json
{
  "type": "new_message",
  "message": {
    "id": "msg_123",
    "user_id": "user_123",
    "content": "Hello everyone!",
    "timestamp": "2024-01-01T00:00:00Z"
  },
  "room": "course_123"
}
```

#### Lesson Progress
```json
{
  "type": "lesson_progress",
  "user_id": "user_123",
  "lesson_id": "lesson_123",
  "progress": 75,
  "completed": false
}
```

## ⚡ Rate Limiting

### Rate Limits
- **Authenticated users**: 1000 requests per hour
- **Unauthenticated users**: 100 requests per hour
- **AI endpoints**: 50 requests per hour
- **File uploads**: 10 requests per hour

### Rate Limit Headers
```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
```

### Rate Limit Exceeded Response
```json
{
  "error": {
    "type": "rate_limit_exceeded",
    "code": 429,
    "message": "Rate limit exceeded. Try again in 3600 seconds.",
    "retry_after": 3600
  }
}
```

## 💡 Examples

### Creating a Course
```bash
curl -X POST "https://api.astralearn.ai/api/v1/courses" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Advanced Python Programming",
    "description": "Master advanced Python concepts",
    "category": "programming",
    "difficulty": "advanced",
    "duration_hours": 60,
    "max_students": 50,
    "settings": {
      "allow_self_enrollment": false,
      "require_approval": true
    }
  }'
```

### Generating AI Content
```bash
curl -X POST "https://api.astralearn.ai/api/v1/ai/generate/lesson" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "course_id": "course_123",
    "topic": "Object-Oriented Programming",
    "difficulty": "intermediate",
    "duration_minutes": 45,
    "learning_objectives": [
      "Understand classes and objects",
      "Learn inheritance and polymorphism"
    ]
  }'
```

### Real-time Chat
```javascript
const ws = new WebSocket('wss://api.astralearn.ai/ws');

// Authenticate
ws.send(JSON.stringify({
  type: 'auth',
  token: 'YOUR_TOKEN'
}));

// Join course room
ws.send(JSON.stringify({
  type: 'join_room',
  room: 'course_123'
}));

// Send message
ws.send(JSON.stringify({
  type: 'message',
  room: 'course_123',
  content: 'Hello everyone!',
  message_type: 'chat'
}));

// Listen for messages
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('Received:', data);
};
```

## 📚 Additional Resources

- **Interactive Documentation**: Visit `/docs` for Swagger UI
- **OpenAPI Schema**: Download from `/openapi.json`
- **Postman Collection**: Available in the repository
- **SDK Libraries**: JavaScript/TypeScript SDK available

This API specification provides a comprehensive guide to all available endpoints, data models, and integration patterns for the AstraLearn AI platform.
