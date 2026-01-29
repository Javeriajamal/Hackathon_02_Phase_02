# Phase-2 Integration: Authentication with Database and Task CRUD

## Overview

This document describes the integration between JWT-based authentication, database operations, and task CRUD functionality in the Evolution of Todo Phase-2 application.

## Architecture

The system follows a secure, multi-layered architecture:

```
API Layer (FastAPI) → Authentication Layer (JWT) → Service Layer → Database Layer (PostgreSQL)
```

## Integration Components

### 1. JWT Authentication Integration

- **Token Creation**: JWT tokens are created upon user registration/login with user_id and email claims
- **Token Verification**: All protected endpoints require a valid JWT token in the Authorization header
- **User Identity Extraction**: The authenticated user's ID is extracted from the JWT token and passed to service functions

### 2. User Isolation Mechanism

- **User ID Scoping**: All task operations are scoped to the authenticated user via their user_id
- **Database-Level Enforcement**: All database queries filter tasks by the user_id to prevent unauthorized access
- **Service-Level Validation**: Each service function validates that the requested operation belongs to the authenticated user

### 3. Task CRUD Operations

#### Create Task
- User authentication required via JWT token
- Task is created with the authenticated user's user_id
- Database enforces foreign key relationship

#### Read Tasks
- User authentication required via JWT token
- All retrieved tasks are filtered by the authenticated user's user_id
- Supports filtering, sorting, and pagination

#### Update Task
- User authentication required via JWT token
- Validates that the task belongs to the authenticated user before updating
- Returns 404 if task doesn't exist or doesn't belong to user

#### Delete Task
- User authentication required via JWT token
- Validates that the task belongs to the authenticated user before deletion
- Returns 404 if task doesn't exist or doesn't belong to user

#### Toggle Task Status
- User authentication required via JWT token
- Validates that the task belongs to the authenticated user before toggling status
- Returns 404 if task doesn't exist or doesn't belong to user

## Security Measures

### Authentication Enforcement
- All task endpoints require JWT authentication
- Invalid or missing tokens result in 401 Unauthorized responses
- Token expiration is properly handled

### User Data Isolation
- Database queries always include `WHERE user_id = authenticated_user_id`
- Cross-user access attempts are prevented at the service layer
- Foreign key constraints enforce data integrity at the database level

### Input Validation
- Pydantic models validate all request data
- Custom validators ensure data integrity
- SQL injection prevention through parameterized queries

## API Endpoints

### Task Endpoints
- `POST /api/tasks/` - Create a new task (requires authentication)
- `GET /api/tasks/` - Get all tasks for authenticated user (requires authentication)
- `GET /api/tasks/{task_id}` - Get specific task (requires authentication, user isolation enforced)
- `PUT /api/tasks/{task_id}` - Update task (requires authentication, user isolation enforced)
- `DELETE /api/tasks/{task_id}` - Delete task (requires authentication, user isolation enforced)
- `PATCH /api/tasks/{task_id}/toggle-status` - Toggle task completion status (requires authentication, user isolation enforced)

### Authentication Endpoints
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/me` - Get current user profile

## Database Schema

### Users Table
- `id`: UUID (Primary Key)
- `email`: String (Unique, Indexed)
- `name`: String
- `password_hash`: String (Hashed with bcrypt)
- `is_active`: Boolean
- `created_at`: DateTime
- `updated_at`: DateTime

### Tasks Table
- `id`: UUID (Primary Key)
- `title`: String
- `description`: Text (Optional)
- `priority`: String (low, medium, high)
- `due_date`: DateTime (Optional)
- `is_completed`: Boolean
- `user_id`: UUID (Foreign Key to users.id)
- `created_at`: DateTime
- `updated_at`: DateTime

## Validation and Error Handling

### Authentication Errors
- `401 Unauthorized`: Invalid or missing JWT token
- `401 Unauthorized`: Inactive user account

### Authorization Errors
- `404 Not Found`: Task doesn't exist or doesn't belong to authenticated user

### Validation Errors
- `400 Bad Request`: Invalid input data
- `422 Unprocessable Entity`: Validation constraints violated

## Testing Considerations

### Security Testing
- Verify that unauthenticated requests are rejected
- Verify that users cannot access other users' tasks
- Test token expiration handling
- Validate input sanitization

### Functional Testing
- Test all CRUD operations with authenticated users
- Verify user isolation at all layers
- Test filtering, sorting, and pagination functionality
- Validate error handling scenarios

## Performance Considerations

- Database indexes on user_id, priority, and completion status for efficient querying
- Connection pooling for database operations
- Proper pagination to handle large datasets
- Caching strategies for frequently accessed data (future enhancement)

## Deployment Notes

- Set `SECRET_KEY` environment variable for JWT signing
- Configure `DATABASE_URL` for PostgreSQL connection
- Ensure HTTPS is used in production for token security
- Implement proper logging for security monitoring