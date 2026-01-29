# Phase-2 Implementation Plan: Task CRUD Operations

## Technical Context

### Feature Requirements
- **Feature**: Task CRUD Operations (Create, Read, Update, Delete, Toggle Status)
- **Reference Spec**: `Phase-2/specs/features/task-crud.md`
- **Technology Stack**:
  - Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS
  - Backend: FastAPI (Python), Pydantic
  - Database: SQLModel, Neon PostgreSQL
  - Authentication: Better Auth with JWT tokens
- **User Isolation**: All operations must be scoped to authenticated user
- **API Design**: RESTful endpoints with proper HTTP status codes

### Architecture Overview
- **Frontend Agent**: Next.js pages, components, API client calls, responsive UI
- **Backend Agent**: FastAPI endpoints, task CRUD operations, JWT verification
- **Database Agent**: SQLModel schemas, migrations, queries
- **Auth Agent**: Better Auth configuration, JWT handling

### Dependencies and Prerequisites
- [ ] Phase-2 project structure initialized
- [ ] Database connection established with Neon PostgreSQL
- [ ] Better Auth configured with JWT support
- [ ] User model implemented with proper authentication
- [ ] Development environment set up with required dependencies

## Constitution Check

### Phase II Compliance
- [x] Technology stack matches Constitution requirements (Next.js, FastAPI, SQLModel, Neon PostgreSQL, Better Auth)
- [x] All APIs require authentication per Constitution
- [x] User data isolation enforced per Constitution
- [x] No CLI patterns used (web-based interface only)
- [x] Agentic development approach followed (no manual coding)
- [x] Spec-driven development approach followed

### Gate Evaluation
- [x] Phase I completed successfully (CLI application working)
- [x] Phase II prerequisites met (tech stack available)
- [x] No forward references to Phase III-V
- [x] Architecture constraints respected

## Phase 0: Research & Clarification

### Research Tasks
1. **Task**: Investigate Best Practices for SQLModel Task Model Implementation
   - **Agent**: Database Agent
   - **Output**: `research/data-model-patterns.md`
   - **Dependencies**: None
   - **Priority**: High

2. **Task**: Research Next.js App Router Patterns for Task Management UI
   - **Agent**: Frontend Agent
   - **Output**: `research/nextjs-patterns.md`
   - **Dependencies**: None
   - **Priority**: High

3. **Task**: Investigate Better Auth JWT Integration with FastAPI
   - **Agent**: Auth Agent
   - **Output**: `research/auth-integration.md`
   - **Dependencies**: Better Auth setup
   - **Priority**: High

4. **Task**: Research FastAPI RESTful API Best Practices for CRUD Operations
   - **Agent**: Backend Agent
   - **Output**: `research/fastapi-patterns.md`
   - **Dependencies**: None
   - **Priority**: High

## Phase 1: Design & Architecture

### 1.1 Data Model Design
- **Agent**: Database Agent
- **Output**: `data-model.md`
- **Dependencies**: Research phase complete
- **Deliverables**:
  - SQLModel Task model definition
  - Database schema with proper relationships
  - Indexing strategy for user isolation
  - Validation rules mapping

### 1.2 API Contract Design
- **Agent**: Backend Agent
- **Output**: `/contracts/task-crud-openapi.yaml`
- **Dependencies**: Data model design complete
- **Deliverables**:
  - Complete OpenAPI specification
  - Endpoint definitions with request/response schemas
  - Error response patterns
  - Authentication requirements

### 1.3 Frontend Component Architecture
- **Agent**: Frontend Agent
- **Output**: `ui-architecture.md`
- **Dependencies**: API contracts defined
- **Deliverables**:
  - Component hierarchy for task management
  - State management approach
  - API client integration patterns
  - Responsive design strategy

## Phase 2: Implementation Plan

### Frontend Plan

#### 2.1 Task List Page Implementation
- **Agent**: Frontend Agent
- **Dependencies**: API contracts, authentication setup
- **Tasks**:
  1. Create `/tasks` page in Next.js App Router
  2. Implement task listing with pagination
  3. Add filtering controls (status, priority, date)
  4. Implement sorting functionality
  5. Add loading and error states
  6. Create task item components with status indicators
- **Verification**:
  - [ ] Task list displays authenticated user's tasks
  - [ ] Filtering works correctly
  - [ ] Pagination works as specified
  - [ ] Loading states are properly displayed

#### 2.2 Task Creation Form Implementation
- **Agent**: Frontend Agent
- **Dependencies**: Task list page complete
- **Tasks**:
  1. Create task creation form component
  2. Implement form validation
  3. Add API call to create task endpoint
  4. Handle success/error responses
  5. Implement optimistic UI updates
- **Verification**:
  - [ ] Form validates all required fields
  - [ ] Task creation API call works
  - [ ] Error handling implemented
  - [ ] Success feedback provided to user

#### 2.3 Task Update Functionality
- **Agent**: Frontend Agent
- **Dependencies**: Task creation form complete
- **Tasks**:
  1. Create task editing form component
  2. Implement edit-in-place functionality
  3. Add API call to update task endpoint
  4. Handle success/error responses
  5. Implement optimistic UI updates
- **Verification**:
  - [ ] Task editing form works correctly
  - [ ] Update API call functions properly
  - [ ] Changes reflect immediately in UI
  - [ ] Error handling implemented

#### 2.4 Task Status Toggle Implementation
- **Agent**: Frontend Agent
- **Dependencies**: Task update functionality complete
- **Tasks**:
  1. Create toggle component for task completion
  2. Add API call to toggle-status endpoint
  3. Update UI immediately on toggle
  4. Handle API errors gracefully
- **Verification**:
  - [ ] Toggle button works for each task
  - [ ] Status updates immediately in UI
  - [ ] API call completes successfully
  - [ ] Error states handled properly

#### 2.5 Task Deletion Implementation
- **Agent**: Frontend Agent
- **Dependencies**: Task update functionality complete
- **Tasks**:
  1. Create delete confirmation dialog
  2. Add API call to delete task endpoint
  3. Remove task from UI immediately on confirmation
  4. Handle API errors and restore UI if needed
- **Verification**:
  - [ ] Confirmation dialog appears before deletion
  - [ ] Task is removed from UI after deletion
  - [ ] API call completes successfully
  - [ ] Error handling prevents accidental data loss

### Backend Plan

#### 2.1 Task Model and Database Schema
- **Agent**: Database Agent
- **Dependencies**: Research phase complete
- **Tasks**:
  1. Define SQLModel Task model with all required fields
  2. Create database migration for task table
  3. Implement proper foreign key relationship to user
  4. Add necessary indexes for performance
  5. Implement validation constraints
- **Verification**:
  - [ ] Model includes all required fields from spec
  - [ ] Foreign key relationship to user table exists
  - [ ] Proper indexes for user isolation exist
  - [ ] Validation constraints prevent data integrity issues

#### 2.2 Authentication Middleware
- **Agent**: Auth Agent
- **Dependencies**: Better Auth setup
- **Tasks**:
  1. Create JWT validation middleware
  2. Extract user ID from JWT token
  3. Verify token validity and expiration
  4. Return appropriate error codes for invalid tokens
- **Verification**:
  - [ ] Middleware validates JWT tokens properly
  - [ ] User ID is extracted from token claims
  - [ ] Invalid/expired tokens return 401 Unauthorized
  - [ ] Valid tokens allow requests to proceed

#### 2.3 Task Creation Endpoint
- **Agent**: Backend Agent
- **Dependencies**: Task model, authentication middleware
- **Tasks**:
  1. Implement POST /api/tasks endpoint
  2. Validate request body against schema
  3. Associate task with authenticated user
  4. Return 201 Created with created task data
  5. Handle validation errors with 400 status
- **Verification**:
  - [ ] Endpoint creates tasks with proper user association
  - [ ] Request validation works correctly
  - [ ] Returns 201 with complete task data
  - [ ] Validation errors return 400 with proper message

#### 2.4 Task List Endpoint
- **Agent**: Backend Agent
- **Dependencies**: Task model, authentication middleware
- **Tasks**:
  1. Implement GET /api/tasks endpoint
  2. Filter tasks by authenticated user ID
  3. Implement query parameter parsing for filters
  4. Implement pagination logic
  5. Return properly formatted response
- **Verification**:
  - [ ] Only authenticated user's tasks are returned
  - [ ] Filtering parameters work correctly
  - [ ] Pagination limits are enforced
  - [ ] Response format matches specification

#### 2.5 Task Detail Endpoints
- **Agent**: Backend Agent
- **Dependencies**: Task model, authentication middleware
- **Tasks**:
  1. Implement GET /api/tasks/{id} endpoint
  2. Verify task belongs to authenticated user
  3. Implement PUT /api/tasks/{id} endpoint
  4. Implement DELETE /api/tasks/{id} endpoint
  5. Return appropriate HTTP status codes
- **Verification**:
  - [ ] GET returns specific task for authenticated user
  - [ ] PUT updates task with proper validation
  - [ ] DELETE removes task and returns 204
  - [ ] Cross-user access returns 403 Forbidden

#### 2.6 Task Status Toggle Endpoint
- **Agent**: Backend Agent
- **Dependencies**: Task detail endpoints
- **Tasks**:
  1. Implement PATCH /api/tasks/{id}/toggle-status endpoint
  2. Verify task belongs to authenticated user
  3. Toggle completion status in database
  4. Return updated status information
- **Verification**:
  - [ ] Endpoint toggles task completion status
  - [ ] Only authenticated user's tasks can be toggled
  - [ ] Returns updated task status
  - [ ] Cross-user access returns 403 Forbidden

### Database Plan

#### 2.1 Task Model Implementation
- **Agent**: Database Agent
- **Dependencies**: None
- **Tasks**:
  1. Create Task model with SQLModel
  2. Define all required fields (id, title, description, etc.)
  3. Implement proper relationships to User model
  4. Add validation constraints
- **Verification**:
  - [ ] Model includes all required fields
  - [ ] Proper relationships exist with User model
  - [ ] Validation constraints are in place
  - [ ] Model can be properly serialized/deserialized

#### 2.2 Database Migrations
- **Agent**: Database Agent
- **Dependencies**: Task model implementation
- **Tasks**:
  1. Create migration script for task table
  2. Include all necessary indexes
  3. Set up foreign key constraints
  4. Test migration on clean database
- **Verification**:
  - [ ] Migration creates table with all required fields
  - [ ] Foreign key constraints are properly set
  - [ ] Indexes support user isolation queries
  - [ ] Migration can be applied and rolled back

#### 2.3 Query Functions
- **Agent**: Database Agent
- **Dependencies**: Task model, migrations
- **Tasks**:
  1. Create function to get tasks by user ID
  2. Create function to create new task
  3. Create function to update task
  4. Create function to delete task
  5. Create function to toggle task status
- **Verification**:
  - [ ] All query functions work correctly
  - [ ] User isolation is maintained in queries
  - [ ] Functions handle edge cases properly
  - [ ] Performance is acceptable for expected data volumes

### Authentication Plan

#### 2.1 Better Auth Configuration
- **Agent**: Auth Agent
- **Dependencies**: None
- **Tasks**:
  1. Configure Better Auth for JWT generation
  2. Set up user registration/login endpoints
  3. Configure token expiration settings
  4. Implement secure password handling
- **Verification**:
  - [ ] User registration works correctly
  - [ ] User login returns valid JWT
  - [ ] Token expiration is properly configured
  - [ ] Passwords are securely hashed

#### 2.2 JWT Integration with FastAPI
- **Agent**: Auth Agent
- **Dependencies**: Better Auth configuration
- **Tasks**:
  1. Create JWT validation utilities
  2. Implement middleware for token extraction
  3. Create user ID extraction from token claims
  4. Handle token refresh if needed
- **Verification**:
  - [ ] JWT tokens can be validated
  - [ ] User ID can be extracted from tokens
  - [ ] Invalid tokens are properly rejected
  - [ ] Token refresh works if applicable

## Phase 3: Testing/Validation Plan

### 3.1 Backend API Testing
- **Agent**: Backend Agent
- **Dependencies**: All backend endpoints implemented
- **Tasks**:
  1. Create unit tests for all API endpoints
  2. Test authentication and authorization
  3. Test input validation
  4. Test error handling
  5. Test user isolation
- **Verification**:
  - [ ] All API endpoints have unit tests
  - [ ] Authentication tests pass
  - [ ] Input validation tests pass
  - [ ] Error handling tests pass
  - [ ] User isolation tests pass

### 3.2 Frontend Component Testing
- **Agent**: Frontend Agent
- **Dependencies**: All frontend components implemented
- **Tasks**:
  1. Create component tests for task list
  2. Test form validation and submission
  3. Test API integration
  4. Test responsive design
  5. Test error states
- **Verification**:
  - [ ] All components have tests
  - [ ] Form validation works correctly
  - [ ] API integration tests pass
  - [ ] Responsive design tests pass
  - [ ] Error state handling tests pass

### 3.3 End-to-End Testing
- **Agent**: All Agents (coordinated)
- **Dependencies**: All components implemented
- **Tasks**:
  1. Test complete task CRUD workflow
  2. Test user authentication flow
  3. Test user isolation between accounts
  4. Test error scenarios
  5. Test performance under load
- **Verification**:
  - [ ] Complete CRUD workflow functions
  - [ ] Authentication flow works end-to-end
  - [ ] User isolation prevents cross-user access
  - [ ] Error scenarios handled gracefully
  - [ ] Performance meets requirements

### 3.4 Security Testing
- **Agent**: Auth Agent
- **Dependencies**: Authentication and API implementation
- **Tasks**:
  1. Test JWT token security
  2. Test user data isolation
  3. Test input sanitization
  4. Test authorization bypass attempts
- **Verification**:
  - [ ] JWT tokens are secure
  - [ ] User data isolation is maintained
  - [ ] Input sanitization prevents injection
  - [ ] Authorization cannot be bypassed

## Implementation Order and Dependencies

### Critical Path
1. Database Agent: Task model and migrations
2. Auth Agent: Better Auth configuration and JWT setup
3. Backend Agent: Authentication middleware
4. Backend Agent: Task CRUD endpoints
5. Frontend Agent: Task list page
6. Frontend Agent: Task creation form
7. Frontend Agent: Task update/delete functionality
8. All Agents: Testing and validation

### Parallelizable Work
- Frontend Agent can work on UI components while backend is being developed
- Database Agent can work on query functions in parallel with model creation
- Auth Agent can work on JWT utilities while backend implements middleware

### Checkpoints
- **Checkpoint 1**: Database model and migrations complete
- **Checkpoint 2**: Authentication setup complete
- **Checkpoint 3**: Backend API endpoints complete
- **Checkpoint 4**: Frontend UI components complete
- **Checkpoint 5**: End-to-end functionality working
- **Checkpoint 6**: All tests passing and security validated