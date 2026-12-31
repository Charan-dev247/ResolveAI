
# ResolveAI

An AI-powered customer support and intelligent ticket resolution platform.

## Problem Statement

Traditional customer support systems require agents to manually
analyze tickets, search knowledge bases, and resolve repetitive
customer issues.

ResolveAI aims to streamline this process through intelligent
ticket management and AI-assisted resolution.

## Implemented Features

- Full-stack ticket management application
- RESTful API with CRUD operations
- Ticket priority and status management
- Ticket filtering by status
- PostgreSQL persistent storage
- SQLAlchemy ORM
- Database connection pooling
- Alembic database migrations
- Repository and service layers
- Transaction management with commit and rollback
- Pydantic data validation
- Centralized exception handling
- Database health checks

## Planned Features

- User authentication and role-based access
- Ticket assignment and agent management
- Intelligent ticket classification
- Knowledge base management
- RAG-powered response suggestions
- Similar ticket retrieval
- Customer-agent conversations
- Notifications and alerts
- Analytics dashboard

## Technology Stack

### Frontend

- React
- TypeScript
- Vite
- Tailwind CSS (planned)

### Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Psycopg
- Alembic

### Database

- PostgreSQL

### AI (Planned)

- Large Language Models
- Retrieval-Augmented Generation (RAG)
- Vector embeddings
- pgvector

## System Architecture

React Frontend
    ↓ REST API / HTTP
FastAPI Backend
    ↓
Service Layer
    ↓
Repository Layer
    ↓
SQLAlchemy ORM
    ↓
Psycopg Driver
    ↓
PostgreSQL Database

## Project Structure

```text
ResolveAI/
├── backend/
│   ├── alembic/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── check_db.py
│   ├── check_repository.py
│   ├── check_service.py
│   ├── .env.example
│   ├── alembic.ini
│   └── requirements.txt
├── frontend/
├── docs/
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Git

### Backend Setup

```powershell
cd backend

python -m venv .venv

.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

### Database Configuration

Create a PostgreSQL database named `resolveai` and an
application database role named `resolveai_app`.

For a new local setup, copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Configure the environment variables using your local
PostgreSQL credentials.

```env
DB_HOST=localhost
DB_PORT=5000
DB_NAME=resolveai
DB_USER=resolveai_app
DB_PASSWORD=your_password
```

Port 5000 is used in the current local development
environment. Change it if PostgreSQL uses another port.

Never commit the actual `.env` file.

### Apply Database Migrations

```powershell
alembic upgrade head
```

### Run Backend

```powershell
python -m uvicorn app.main:app --reload
```

Backend: http://localhost:8000

API documentation: http://localhost:8000/docs

### Run Frontend

From the project root:

```powershell
cd frontend

npm install

npm run dev
```

Frontend: http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/tickets | Create ticket |
| GET | /api/v1/tickets | Retrieve tickets |
| GET | /api/v1/tickets/{id} | Retrieve a ticket |
| PUT | /api/v1/tickets/{id} | Replace ticket details |
| PATCH | /api/v1/tickets/{id} | Update ticket status |
| DELETE | /api/v1/tickets/{id} | Delete ticket |
| GET | /health | Backend health check |
| GET | /health/db | Database health check |

## Testing

Standalone database integration checks:

```powershell
python check_db.py
python check_repository.py
python check_service.py
```

The application also supports manual testing through
Swagger UI and the React frontend.

## Development Principles

- Modular and layered architecture
- Separation of concerns
- Repository design pattern
- Dependency injection
- Transaction management
- Principle of least privilege
- Environment-based configuration

## Project Status

Under active development.

- [x] Level 1 — Project setup and full-stack fundamentals
- [x] Level 2 — Database design and persistent storage
- [ ] Remaining development levels
- [ ] Production deployment

AI capabilities will be integrated incrementally after
the core customer support platform is established.
