# Phase-2 Feature Specification: Task CRUD Operations

## Feature Overview

This specification defines the Task CRUD (Create, Read, Update, Delete) operations for the Evolution of Todo project in Phase-2. The feature enables authenticated users to manage their personal tasks through a full-featured web interface with persistent storage and proper user isolation.

The feature encompasses all basic task management operations: creating new tasks, viewing existing tasks, updating task properties, marking tasks as complete/incomplete, and deleting tasks. All operations are secured through JWT authentication and properly isolated to the authenticated user.

## User Stories

### As an authenticated user, I want to:
- **Create tasks**: Create new tasks with title, description, priority, due date, and status
- **View tasks**: See all my tasks in a list format with filtering and sorting capabilities
- **Update tasks**: Modify task details such as title, description, priority, due date, and status
- **Mark tasks complete/incomplete**: Toggle the completion status of tasks
- **Delete tasks**: Remove tasks I no longer need
- **Search tasks**: Find specific tasks by title or content
- **Filter tasks**: View tasks based on status (completed, pending), priority (high, medium, low), or due date

## Acceptance Criteria

### Backend Acceptance Criteria
- [ ] API endpoints exist for all CRUD operations (POST, GET, PUT, DELETE)
- [ ] All endpoints require valid JWT authentication
- [ ] User data is properly isolated - users can only access their own tasks
- [ ] Proper HTTP status codes are returned (200, 201, 400, 401, 403, 404, 500)
- [ ] Input validation is implemented for all task properties
- [ ] Database constraints prevent data integrity issues
- [ ] Error responses follow consistent format with meaningful messages
- [ ] Task creation includes proper timestamp and user association
- [ ] Bulk operations are not allowed (only single task operations)

### Frontend Acceptance Criteria
- [ ] User can create new tasks through a form interface
- [ ] Task list displays all user's tasks with relevant information
- [ ] Task items show status (complete/incomplete), priority, due date, and title
- [ ] User can edit task details through an inline or modal interface
- [ ] User can toggle task completion status with a single click
- [ ] User can delete tasks with confirmation prompt
- [ ] Loading states are displayed during API operations
- [ ] Error messages are shown when operations fail
- [ ] Task form validates inputs before submission
- [ ] Responsive design works on mobile and desktop devices

## API Requirements

### RESTful Endpoints
```
POST   /api/tasks/          # Create a new task
GET    /api/tasks/          # Get all user's tasks with optional filters
GET    /api/tasks/{id}      # Get a specific task
PUT    /api/tasks/{id}      # Update a specific task
DELETE /api/tasks/{id}      # Delete a specific task
PATCH  /api/tasks/{id}/toggle-status  # Toggle task completion status
```

### Request/Response Formats

#### Create Task (POST /api/tasks/)
**Request Body:**
```json
{
  "title": "string (required, max 255 chars)",
  "description": "string (optional, max 1000 chars)",
  "priority": "enum (low, medium, high)",
  "due_date": "ISO 8601 date string (optional)",
  "is_completed": "boolean (default: false)"
}
```

**Response (201 Created):**
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "priority": "string",
  "due_date": "ISO 8601 date string or null",
  "is_completed": "boolean",
  "created_at": "ISO 8601 datetime",
  "updated_at": "ISO 8601 datetime",
  "user_id": "uuid"
}
```

#### Get All Tasks (GET /api/tasks/)
**Query Parameters:**
- `status`: "completed", "pending", or "all"
- `priority`: "low", "medium", "high", or "all"
- `sort`: "created_at", "due_date", "priority", or "title"
- `order`: "asc" or "desc"
- `limit`: number (default: 50, max: 100)
- `offset`: number (default: 0)

**Response (200 OK):**
```json
{
  "tasks": [
    {
      "id": "uuid",
      "title": "string",
      "description": "string",
      "priority": "string",
      "due_date": "ISO 8601 date string or null",
      "is_completed": "boolean",
      "created_at": "ISO 8601 datetime",
      "updated_at": "ISO 8601 datetime"
    }
  ],
  "total": "number",
  "limit": "number",
  "offset": "number"
}
```

#### Update Task (PUT /api/tasks/{id})
**Request Body:** Same as create task
**Response (200 OK):** Same as create task response

#### Delete Task (DELETE /api/tasks/{id})
**Response (204 No Content)**

#### Toggle Task Status (PATCH /api/tasks/{id}/toggle-status)
**Response (200 OK):**
```json
{
  "id": "uuid",
  "is_completed": "boolean"
}
```

## Database Requirements

### Task Model (SQLModel)
- **id**: UUID, primary key, auto-generated
- **title**: String(255), not null
- **description**: Text(1000), nullable
- **priority**: Enum('low', 'medium', 'high'), default 'medium'
- **due_date**: DateTime, nullable
- **is_completed**: Boolean, default false
- **created_at**: DateTime, auto-generated
- **updated_at**: DateTime, auto-generated
- **user_id**: UUID, foreign key to user table, not null

### Database Constraints
- Foreign key constraint linking user_id to users table
- Index on user_id for efficient user-based queries
- Index on (user_id, is_completed) for filtered queries
- Index on (user_id, priority) for priority-based queries
- Index on (user_id, due_date) for due date queries
- Title length validation (max 255 characters)
- Description length validation (max 1000 characters)

## Authentication Requirements

### JWT Token Validation
- All task endpoints require valid JWT token in Authorization header
- Token must be validated for each request
- User ID must be extracted from JWT claims
- Requests must be scoped to authenticated user's data only

### Authorization Headers
- Requests must include `Authorization: Bearer {jwt_token}`
- Invalid tokens return 401 Unauthorized
- Expired tokens return 401 Unauthorized
- Tokens without proper user claims return 403 Forbidden

### User Isolation
- Users can only access, modify, or delete their own tasks
- Attempting to access another user's tasks returns 403 Forbidden
- Task creation automatically associates with authenticated user
- Bulk operations are not permitted

## Edge Cases

### Input Validation Edge Cases
- Empty or whitespace-only titles should return 400 Bad Request
- Invalid date formats should return 400 Bad Request
- Invalid priority values should return 400 Bad Request
- Missing required fields should return 400 Bad Request
- Due dates in the past should be allowed but validated
- Very long titles or descriptions should return 400 Bad Request

### Authentication Edge Cases
- Requests without Authorization header return 401 Unauthorized
- Malformed JWT tokens return 401 Unauthorized
- Expired JWT tokens return 401 Unauthorized
- Invalid user IDs in JWT claims return 401 Unauthorized
- Deleted users with valid tokens return 401 Unauthorized

### Business Logic Edge Cases
- Attempting to update non-existent tasks returns 404 Not Found
- Attempting to delete non-existent tasks returns 404 Not Found
- Attempting to access another user's task returns 403 Forbidden
- Concurrent updates to the same task should be handled gracefully
- Database connection failures return 500 Internal Server Error

### Performance Edge Cases
- Large number of tasks should be paginated (max 100 per page)
- Filtering on large datasets should use proper indexing
- Sorting should be limited to prevent performance issues
- Bulk operations should be prevented to avoid performance degradation

## Error Handling

### HTTP Status Codes
- **200 OK**: Successful GET, PUT, PATCH requests
- **201 Created**: Successful POST request
- **204 No Content**: Successful DELETE request
- **400 Bad Request**: Invalid input data
- **401 Unauthorized**: Missing or invalid authentication
- **403 Forbidden**: Valid auth but insufficient permissions
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server-side errors

### Error Response Format
```json
{
  "detail": "Human-readable error message",
  "error_code": "Machine-readable error code",
  "timestamp": "ISO 8601 datetime"
}
```

## Compliance with Constitution and Phase-2 CLAUDE.md

This specification adheres to:
- Phase-2 technology stack requirements (Next.js, FastAPI, SQLModel, Neon PostgreSQL, Better Auth)
- Agentic development constraints (no manual coding)
- User isolation requirements (all data properly scoped to authenticated users)
- Authentication requirements (all endpoints require JWT authentication)
- Security requirements (proper validation, sanitization, and error handling)
- Architecture requirements (proper separation of concerns)
- Quality requirements (readable, maintainable, secure code)