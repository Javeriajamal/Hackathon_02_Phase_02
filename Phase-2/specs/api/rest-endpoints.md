# Phase-2 API Specification: REST Endpoints

## Overview

This specification defines the REST API endpoints for the Evolution of Todo project in Phase-2. The API provides a comprehensive interface for all application functionality, following RESTful principles and proper HTTP status codes. All endpoints require JWT authentication and enforce user data isolation.

## API Design Principles

- **RESTful Design**: Follow REST conventions for resource-based URLs
- **Authentication**: All endpoints (except auth) require JWT tokens
- **User Isolation**: All data access scoped to authenticated user
- **Consistent Responses**: Standardized response formats
- **Proper Status Codes**: Follow HTTP standards for success/error responses
- **Input Validation**: All inputs validated before processing

## Authentication Endpoints

### User Registration
- **Endpoint**: `POST /api/auth/register`
- **Authentication**: None (public)
- **Description**: Register a new user account
- **Request Body**: User registration details
- **Response**: Created user with JWT token
- **Status Codes**: 201 (Created), 400 (Bad Request), 409 (Conflict)

### User Login
- **Endpoint**: `POST /api/auth/login`
- **Authentication**: None (public)
- **Description**: Authenticate user and return JWT token
- **Request Body**: User credentials
- **Response**: JWT token and user information
- **Status Codes**: 200 (OK), 400 (Bad Request), 401 (Unauthorized)

### Get Current User
- **Endpoint**: `GET /api/auth/me`
- **Authentication**: JWT required
- **Description**: Get information about authenticated user
- **Response**: User profile information
- **Status Codes**: 200 (OK), 401 (Unauthorized)

## Task Management Endpoints

### Create Task
- **Endpoint**: `POST /api/tasks/`
- **Authentication**: JWT required
- **Description**: Create a new task for authenticated user
- **Request Body**: Task creation data
- **Response**: Created task object
- **Status Codes**: 201 (Created), 400 (Bad Request), 401 (Unauthorized)

### Get All Tasks
- **Endpoint**: `GET /api/tasks/`
- **Authentication**: JWT required
- **Description**: Get all tasks for authenticated user with filtering
- **Query Parameters**: status, priority, sort, order, limit, offset
- **Response**: Paginated list of user's tasks
- **Status Codes**: 200 (OK), 401 (Unauthorized)

### Get Specific Task
- **Endpoint**: `GET /api/tasks/{id}`
- **Authentication**: JWT required
- **Description**: Get a specific task for authenticated user
- **Response**: Task object
- **Status Codes**: 200 (OK), 401 (Unauthorized), 403 (Forbidden), 404 (Not Found)

### Update Task
- **Endpoint**: `PUT /api/tasks/{id}`
- **Authentication**: JWT required
- **Description**: Update a specific task for authenticated user
- **Request Body**: Task update data
- **Response**: Updated task object
- **Status Codes**: 200 (OK), 400 (Bad Request), 401 (Unauthorized), 403 (Forbidden), 404 (Not Found)

### Delete Task
- **Endpoint**: `DELETE /api/tasks/{id}`
- **Authentication**: JWT required
- **Description**: Delete a specific task for authenticated user
- **Response**: No content
- **Status Codes**: 204 (No Content), 401 (Unauthorized), 403 (Forbidden), 404 (Not Found)

### Toggle Task Status
- **Endpoint**: `PATCH /api/tasks/{id}/toggle-status`
- **Authentication**: JWT required
- **Description**: Toggle completion status of a specific task
- **Response**: Updated task status
- **Status Codes**: 200 (OK), 401 (Unauthorized), 403 (Forbidden), 404 (Not Found)

## Error Response Format

All error responses follow this standard format:
```json
{
  "detail": "Human-readable error message",
  "error_code": "Machine-readable error code",
  "timestamp": "ISO 8601 datetime"
}
```

## Success Response Format

Successful responses follow these patterns:
- **GET requests**: Return resource object or list of resources
- **POST requests**: Return created resource with 201 status
- **PUT requests**: Return updated resource with 200 status
- **DELETE requests**: Return 204 status with no content
- **PATCH requests**: Return updated resource or status with 200 status

## HTTP Status Codes

### Success Codes
- **200 OK**: Request successful
- **201 Created**: Resource successfully created
- **204 No Content**: Request successful, no content to return

### Client Error Codes
- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Missing or invalid authentication
- **403 Forbidden**: Valid auth but insufficient permissions
- **404 Not Found**: Resource not found
- **409 Conflict**: Resource conflict (e.g., duplicate email)

### Server Error Codes
- **500 Internal Server Error**: Server-side error

## Security Requirements

### Authentication Headers
- All protected endpoints require `Authorization: Bearer {jwt_token}`
- Authentication middleware validates all tokens
- Invalid/expired tokens return 401 Unauthorized

### User Isolation
- All data access scoped to authenticated user ID
- Cross-user access attempts return 403 Forbidden
- User ID extracted from JWT claims for all operations

## Pagination and Filtering

### Standard Query Parameters
- `limit`: Number of items per page (default: 50, max: 100)
- `offset`: Number of items to skip (default: 0)
- `sort`: Field to sort by (default: created_at)
- `order`: Sort order (asc/desc, default: desc)

### Task-Specific Parameters
- `status`: Filter by completion status (completed, pending, all)
- `priority`: Filter by priority (low, medium, high, all)
- `due_date`: Filter by due date range (specific date, range)

## API Documentation

### OpenAPI/Swagger
- Auto-generated documentation available at `/docs`
- Interactive API explorer for testing endpoints
- Complete request/response schema definitions
- Example requests and responses

### API Versioning
- Current version: v1 (default)
- Future versions will follow `/api/v2/` pattern
- Backward compatibility maintained for major versions