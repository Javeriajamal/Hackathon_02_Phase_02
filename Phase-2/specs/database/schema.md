# Phase-2 Database Specification: Schema Design

## Overview

This specification defines the database schema for the Evolution of Todo project in Phase-2. The schema uses SQLModel with Neon PostgreSQL and includes proper relationships, constraints, and indexing for optimal performance and data integrity. The design enforces user data isolation and supports all required application functionality.

## Database Technology Stack

- **ORM**: SQLModel (combining SQLAlchemy and Pydantic)
- **Database**: Neon Serverless PostgreSQL
- **Connection Management**: SQLAlchemy connection pooling
- **Migrations**: Alembic-based schema evolution
- **Security**: Proper access controls and data isolation

## User Table Schema

### Table: `users`
- **id**: UUID (Primary Key, auto-generated)
  - Type: UUID, not null
  - Default: gen_random_uuid() (PostgreSQL function)
  - Unique: Yes

- **email**: String(255)
  - Type: VARCHAR(255), not null
  - Unique: Yes
  - Constraints: Valid email format (application level)

- **password_hash**: String(255)
  - Type: VARCHAR(255), not null
  - Constraints: Not empty

- **name**: String(100)
  - Type: VARCHAR(100), nullable
  - Constraints: Max length 100 chars

- **is_active**: Boolean
  - Type: BOOLEAN
  - Default: true

- **created_at**: DateTime
  - Type: TIMESTAMP WITH TIME ZONE
  - Default: CURRENT_TIMESTAMP
  - Not null

- **updated_at**: DateTime
  - Type: TIMESTAMP WITH TIME ZONE
  - Default: CURRENT_TIMESTAMP
  - Not null

### Indexes for `users` table
- `idx_users_email`: Single column index on `email` (for login queries)
- `idx_users_created_at`: Single column index on `created_at` (for sorting)

### Constraints for `users` table
- `uq_users_email`: Unique constraint on `email`
- `ck_users_email_length`: Check constraint for email length (max 255 chars)
- `ck_users_password_not_empty`: Check constraint for non-empty password hash

## Task Table Schema

### Table: `tasks`
- **id**: UUID (Primary Key, auto-generated)
  - Type: UUID, not null
  - Default: gen_random_uuid() (PostgreSQL function)
  - Unique: Yes

- **title**: String(255)
  - Type: VARCHAR(255), not null
  - Constraints: Not empty, max length 255 chars

- **description**: Text
  - Type: TEXT, nullable
  - Constraints: Max length 1000 chars

- **priority**: Enum
  - Type: VARCHAR(20), not null
  - Default: 'medium'
  - Values: 'low', 'medium', 'high'

- **due_date**: DateTime
  - Type: TIMESTAMP WITH TIME ZONE, nullable

- **is_completed**: Boolean
  - Type: BOOLEAN
  - Default: false

- **created_at**: DateTime
  - Type: TIMESTAMP WITH TIME ZONE
  - Default: CURRENT_TIMESTAMP
  - Not null

- **updated_at**: DateTime
  - Type: TIMESTAMP WITH TIME ZONE
  - Default: CURRENT_TIMESTAMP
  - Not null

- **user_id**: UUID (Foreign Key)
  - Type: UUID, not null
  - References: `users.id`
  - On Delete: CASCADE (if user is deleted, all their tasks are deleted)
  - On Update: CASCADE

### Indexes for `tasks` table
- `idx_tasks_user_id`: Single column index on `user_id` (for user isolation queries)
- `idx_tasks_user_completed`: Composite index on `(user_id, is_completed)` (for filtering)
- `idx_tasks_user_priority`: Composite index on `(user_id, priority)` (for priority filtering)
- `idx_tasks_user_due_date`: Composite index on `(user_id, due_date)` (for date filtering)
- `idx_tasks_created_at`: Single column index on `created_at` (for sorting)

### Constraints for `tasks` table
- `fk_tasks_user_id`: Foreign key constraint linking to users table
- `ck_tasks_title_not_empty`: Check constraint for non-empty title
- `ck_tasks_title_length`: Check constraint for title length (max 255 chars)
- `ck_tasks_description_length`: Check constraint for description length (max 1000 chars)
- `ck_tasks_priority_values`: Check constraint for valid priority values
- `ck_tasks_future_due_date`: Check constraint for future due dates (optional)

## Additional Database Considerations

### Security and Isolation
- All data access must be properly scoped to authenticated user ID
- Foreign key constraints enforce referential integrity
- User isolation enforced at both database and application levels
- No cross-user data access is possible through database constraints

### Performance Optimization
- Proper indexing strategy for common query patterns
- Efficient foreign key relationships
- Optimized query execution plans
- Connection pooling for high concurrency

### Data Integrity
- Primary key constraints ensure uniqueness
- Foreign key constraints maintain referential integrity
- Check constraints enforce business rules at database level
- Not null constraints prevent invalid data entry

### Migration Strategy
- Alembic-based migration scripts for schema evolution
- Version-controlled schema changes
- Rollback capabilities for failed migrations
- Environment-specific migration execution

## Relationships

### User to Tasks (One-to-Many)
- One user can have many tasks
- Foreign key in tasks table references users table
- CASCADE delete ensures data consistency
- User ID required for all task operations

## Database Access Patterns

### Common Queries
1. Get all tasks for a user: `SELECT * FROM tasks WHERE user_id = ?`
2. Filter tasks by completion status: `SELECT * FROM tasks WHERE user_id = ? AND is_completed = ?`
3. Filter tasks by priority: `SELECT * FROM tasks WHERE user_id = ? AND priority = ?`
4. Get task by ID for user: `SELECT * FROM tasks WHERE user_id = ? AND id = ?`
5. Pagination: `SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC LIMIT ? OFFSET ?`

### Index Usage
- User-based queries use `idx_tasks_user_id` index
- Filtered queries use composite indexes
- Sorting queries use `idx_tasks_created_at` index
- All queries properly scoped to authenticated user ID

## Compliance with Constitution and Phase-2 CLAUDE.md

This specification adheres to:
- Phase-2 technology stack requirements (SQLModel, Neon PostgreSQL)
- Agentic development constraints (no manual database manipulation)
- User isolation requirements (foreign key relationships enforce isolation)
- Security requirements (proper constraints and access controls)
- Architecture requirements (proper ORM usage)
- Quality requirements (data integrity and performance)