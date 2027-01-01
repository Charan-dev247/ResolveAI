
# ResolveAI

An AI-powered customer support and intelligent ticket resolution platform designed to streamline customer support operations through multi-tenant ticket management and AI-assisted resolution.

## Problem Statement

Traditional customer support systems require agents to manually analyze tickets, search knowledge bases, and resolve repetitive customer issues.

ResolveAI aims to streamline this process through intelligent ticket management, organization-level data isolation, and AI-assisted resolution.

## Implemented Features

- Full-stack ticket management
- Ticket creation, retrieval, replacement, and deletion
- Ticket priority and status management
- PostgreSQL-backed persistent storage
- Multi-tenant database architecture
- Organization and user management at the database level
- Organization-scoped ticket operations
- Ticket assignment and unassignment
- Cross-organization assignment prevention
- Assignee role and active-user validation
- Centralized exception handling
- Dashboard with ticket statistics
- Automated tenant isolation integration tests

## Planned Features

- User authentication and authorization
- Role-based access control (RBAC)
- Organization administration
- Customer portal and agent workspace
- Ticket conversations
- Intelligent ticket classification
- Knowledge base management
- Vector embeddings and similar ticket retrieval
- RAG-powered response suggestions
- Advanced analytics dashboard
- Notifications
- Production deployment

## Technology Stack

### Frontend

- React
- TypeScript
- Tailwind CSS
- Vite
- Fetch API

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

### Database

- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Psycopg

### Testing

- FastAPI TestClient
- HTTPX
- Swagger UI

### AI (Planned)

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Vector embeddings
- Vector database

## System Architecture

```text
React Frontend
      |
      | REST API / HTTP
      v
FastAPI Router
      |
      | Dependency Injection
      | Tenant Context
      v
Service Layer
      |
      | Business Logic and Transactions
      v
Repository Layer
      |
      | Tenant-scoped Database Queries
      v
SQLAlchemy ORM
      |
      | Psycopg
      v
PostgreSQL
```

## Multi-Tenancy Architecture

ResolveAI uses a shared-database, shared-schema multi-tenancy architecture.

Every ticket belongs to an organization, and repository queries are scoped using the organization ID supplied through TenantContext.

This prevents cross-organization access through the implemented ticket operations when a trusted tenant context is supplied.

The current implementation uses a temporary development tenant context. Production authentication and role-based authorization are planned for subsequent development levels.

## Database Design

### Organizations

Represents individual organizations using ResolveAI.

### Users

Represents administrators, support agents, and customers belonging to an organization.

### Tickets

Represents customer support tickets, including:

- Organization ownership
- Creator information
- Optional agent assignment
- Priority
- Status

### Relationships

- Organization to Users: One-to-Many
- Organization to Tickets: One-to-Many
- User to Created Tickets: One-to-Many
- User to Assigned Tickets: One-to-Many

## API Endpoints

Base URL: `/api/v1/tickets`

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | / | Create ticket |
| GET | / | List organization tickets |
| GET | /{id} | Retrieve ticket |
| PUT | /{id} | Replace ticket |
| PATCH | /{id} | Update ticket status |
| DELETE | /{id} | Delete ticket |
| PATCH | /{id}/assign | Assign or unassign ticket |

## Engineering Concepts

- Layered backend architecture
- Repository and service design patterns
- Dependency injection
- REST API design
- Multi-tenancy
- Referential integrity
- Database indexing
- Schema migrations
- Data backfilling
- Transaction management
- Centralized exception handling
- Automated integration testing
- Component-based frontend architecture
- React state management

## Local Development

### Backend

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment.

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Configure PostgreSQL and the backend environment variables using the provided environment example.

Apply migrations:

```bash
alembic upgrade head
```

Start the backend:

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Configure the frontend environment variables using its environment example if required.

Frontend:

http://localhost:5173

### Testing

After configuring the local development database and required development users:

```bash
cd backend
python test_tenant_isolation.py
```

Run integration tests only against a development database.

Verify the frontend production build:

```bash
cd frontend
npm run build
```

## Development Progress

- [x] Level 1 - Project initialization and basic MVP
- [x] Level 2 - Database integration and persistent storage
- [x] Level 3 - Database relationships and multi-tenancy
- [ ] Next milestone - Authentication and authorization
- [ ] Advanced customer support features
- [ ] AI and RAG integration
- [ ] Production readiness and deployment

## Project Status

Under active development.
