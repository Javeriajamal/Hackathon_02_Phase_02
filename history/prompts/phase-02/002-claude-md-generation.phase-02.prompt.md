# PHR: CLAUDE.md Files Generation for Phase-2

## Metadata
- **ID**: 002
- **Title**: CLAUDE.md Files Generation for Phase-2
- **Stage**: misc
- **Date**: 2026-01-04
- **Surface**: agent
- **Model**: claude-sonnet-4-5-20250929
- **Feature**: phase-2
- **Branch**: main
- **User**: system
- **Command**: generation of frontend and backend CLAUDE.md files
- **Labels**: [documentation, claude-md, frontend, backend, phase-2]
- **Links**:
  - SPEC: null
  - TICKET: null
  - ADR: null
  - PR: null

## Files
- Phase-2/backend/CLAUDE.md
- Phase-2/frontend/CLAUDE.md

## Prompt Text
```
Claude, generate the CLAUDE.md files for Phase-2 of the Evolution of Todo project:

1. **Phase-2/backend/CLAUDE.md**
   - Include guidelines for backend implementation using FastAPI, SQLModel, and Neon PostgreSQL.
   - Specify project structure: main.py, models/, routers/, services/, middleware/.
   - Describe API conventions, error handling, Pydantic usage, and JWT verification.
   - Include instructions for connecting to the database via environment variables.
   - Specify that all code must follow spec-driven, agentic development rules.

2. **Phase-2/frontend/CLAUDE.md**
   - Include guidelines for frontend implementation using Next.js 16+, TypeScript, Tailwind CSS.
   - Describe App Router structure, components/, services/, types/, and API client usage.
   - Explain how to attach JWT tokens to requests and handle authentication.
   - Include styling conventions, server vs client components, and component reuse rules.
   - Specify that all code must follow spec-driven, agentic development rules.

**Instructions for Claude:**
- Output only the Markdown content for each CLAUDE.md file.
- Place each CLAUDE.md in its respective folder (`Phase-2/backend/` and `Phase-2/frontend/`).
- Include enough detail for implementation guidance, patterns, and project conventions.
- Log all generated content in Phase-2 PHR history.

Save the generated files in their respective directories:
- Phase-2/backend/CLAUDE.md
- Phase-2/frontend/CLAUDE.md
```

## Response Text
```
Successfully generated two CLAUDE.md files for Phase-2:

1. Phase-2/backend/CLAUDE.md:
   - Provides comprehensive guidelines for FastAPI implementation
   - Details project structure with main.py, models/, routers/, services/, middleware/
   - Describes API conventions, error handling, and Pydantic usage
   - Explains JWT verification and database connection via environment variables
   - Specifies agentic development constraints and spec-driven workflow

2. Phase-2/frontend/CLAUDE.md:
   - Provides comprehensive guidelines for Next.js 16+ implementation
   - Details App Router structure and component organization
   - Explains API client usage and JWT token handling
   - Includes styling conventions with Tailwind CSS
   - Specifies agentic development constraints and spec-driven workflow

Both files include detailed implementation guidance, patterns, and project conventions following spec-driven, agentic development principles.
```

## Outcome
Successfully created comprehensive CLAUDE.md files for both frontend and backend directories with detailed implementation guidelines, project conventions, and agentic development constraints.

## Evaluation
The CLAUDE.md files provide thorough documentation for both frontend and backend development in Phase-2, ensuring consistency and adherence to project standards while following spec-driven, agentic development principles. The files will serve as authoritative guides for future development.