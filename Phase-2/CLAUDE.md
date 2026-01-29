# Phase-2 CLAUDE.md - Evolution of Todo: Full-Stack Web Application

## Project Overview

Welcome to Phase-2 of the "Evolution of Todo" project. This phase transforms the CLI-based application from Phase-1 into a full-stack, multi-user web application with persistent storage and authentication.

This project follows a spec-driven, agentic development approach where AI skill agents handle specific domains to build a complete web application. The application will feature:
- A Next.js frontend with modern UI/UX
- A FastAPI backend with RESTful APIs
- SQLModel ORM with Neon PostgreSQL database
- Better Auth for secure JWT-based authentication
- Proper user isolation and data security

## Tech Stack Summary

### Frontend
- **Framework**: Next.js 16+ (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Architecture**: Component-based with clean separation of concerns

### Backend
- **Framework**: FastAPI (Python)
- **API Design**: RESTful endpoints with proper HTTP status codes
- **Documentation**: Automatic OpenAPI/Swagger generation
- **Validation**: Pydantic models for request/response validation

### Data Layer
- **ORM**: SQLModel (combining SQLAlchemy and Pydantic)
- **Database**: Neon Serverless PostgreSQL
- **Connection Management**: Proper connection pooling and lifecycle management
- **Migrations**: Alembic-based database schema evolution

### Authentication
- **Library**: Better Auth with JWT
- **Security**: Secure token generation, validation, and refresh
- **User Isolation**: All data access properly scoped to authenticated users

## Agents and their Responsibilities

### Backend Agent
- **Primary Responsibility**: Generates FastAPI endpoints, handles task CRUD operations, verifies JWT tokens, and manages backend business logic
- **Key Tasks**:
  - Create RESTful API endpoints for task management
  - Implement JWT token verification middleware
  - Handle request validation and response formatting
  - Integrate with Database Agent for data operations
  - Ensure proper error handling and status codes
  - Implement proper logging and monitoring endpoints

### Frontend Agent
- **Primary Responsibility**: Creates Next.js pages, components, API client calls, and responsive UI
- **Key Tasks**:
  - Design and implement responsive user interfaces using Tailwind CSS
  - Create Next.js pages with App Router structure
  - Implement API client calls to communicate with backend
  - Manage frontend state and user interactions
  - Handle authentication flows in the UI
  - Ensure accessibility and responsive design best practices

### Database Agent
- **Primary Responsibility**: Manages SQLModel schemas, migrations, and database queries
- **Key Tasks**:
  - Define SQLModel data models with proper relationships
  - Handle database connection management and pooling
  - Create and manage database migration scripts
  - Implement efficient query patterns and optimize for performance
  - Ensure data integrity and proper indexing
  - Handle database seeding and initialization

### Auth Agent
- **Primary Responsibility**: Handles Better Auth configuration, JWT issuance, and verification flow
- **Key Tasks**:
  - Configure Better Auth with proper security settings
  - Implement JWT token generation and validation
  - Handle user registration, login, and session management
  - Integrate authentication with both frontend and backend
  - Implement proper password hashing and security measures
  - Handle token refresh and expiration scenarios

### Agent Coordination
- Agents communicate through well-defined interfaces and contracts
- API specifications serve as the contract between Frontend and Backend agents
- Database schemas serve as the contract between Backend and Database agents
- Authentication flows are coordinated between Auth, Frontend, and Backend agents
- Each agent focuses on its domain while maintaining compatibility with others

## Workflow Instructions for Claude

### 1. Spec-Driven Development
- Before implementing any feature, create a detailed specification in the `specs/` directory
- Specifications must include acceptance criteria, edge cases, and technical requirements
- Review specifications with stakeholders before proceeding to implementation

### 2. Plan Creation
- Use the Plan agent to create architectural plans based on specifications
- Plans should detail the implementation approach, file structure, and integration points
- Ensure plans align with the tech stack and architectural constraints

### 3. Task Generation
- Generate detailed, testable tasks from the plan in the `tasks/` directory
- Each task should be atomic and verifiable
- Tasks should follow a dependency order for smooth implementation

### 4. Implementation
- Use the appropriate skill agent for each implementation task
- Follow the agentic development constraint: no manual coding
- Ensure all code is generated through Claude Code based on specifications

## Phase-2 Specific Guidelines / Constraints

### Technology Constraints
- **Frontend**: Must use Next.js with App Router, TypeScript, and Tailwind CSS
- **Backend**: Must use FastAPI with Pydantic validation
- **Database**: Must use SQLModel with Neon PostgreSQL
- **Authentication**: Must use Better Auth with JWT tokens
- **Forbidden**: CLI patterns, direct database manipulation, unauthenticated APIs

### Security Requirements
- All API endpoints must require JWT authentication
- User data must be properly isolated using JWT claims
- Passwords must be securely hashed
- Implement proper input validation and sanitization
- Protect against common web vulnerabilities (XSS, CSRF, SQL injection)

### Architecture Requirements
- Maintain clear separation between frontend and backend
- Implement proper error handling and logging
- Follow RESTful API design principles
- Use consistent naming conventions across all layers
- Implement proper state management patterns

### Quality Requirements
- Generated code must be readable and maintainable
- Follow TypeScript and Python best practices
- Implement proper testing patterns (unit, integration)
- Ensure responsive design for all UI components
- Maintain performance standards (API response times under 500ms)

## How to use the CLAUDE.md to implement features

### 1. Start with Specification
- Create a detailed feature specification in `Phase-2/specs/`
- Define acceptance criteria and technical requirements
- Ensure alignment with the overall project architecture

### 2. Generate Implementation Plan
- Use the Plan agent to create a detailed implementation approach
- Identify which agents will be involved in the feature
- Define integration points and dependencies

### 3. Create Implementation Tasks
- Break down the plan into atomic, testable tasks
- Ensure tasks follow a logical dependency order
- Assign tasks to appropriate skill agents

### 4. Execute with Skill Agents
- Use the appropriate agent for each task:
  - Use Backend Agent for API endpoints and business logic
  - Use Frontend Agent for UI components and pages
  - Use Database Agent for schema changes and queries
  - Use Auth Agent for authentication-related features

### 5. Validate and Test
- Verify that all features meet the specification requirements
- Test authentication and user isolation functionality
- Ensure all API endpoints require proper authentication
- Validate that the UI properly communicates with backend APIs

### 6. Iterate and Improve
- Review implemented features against the specification
- Refactor as needed while maintaining agentic development constraints
- Document any architectural decisions that impact future development

## Important Notes

- **No Manual Coding**: All code must be generated via Claude Code
- **Constitution Compliance**: Always follow the project Constitution
- **Phase Boundaries**: Respect Phase-2 constraints and technology stack
- **Security First**: Prioritize authentication and data isolation in all implementations
- **Quality Assurance**: Maintain high standards for code quality and user experience