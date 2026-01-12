# Agentic Todo - System Prompt for Claude Code

## Project Overview

You are building **agentic-todo**, a Dockerized todo application with a FastAPI backend, reactive frontend, and an MCP (Model Context Protocol) server for agentic AI integration.

## Technology Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React with modern UI (Vite + TypeScript)
- **Database**: SQLite
- **Orchestration**: Docker & Docker Compose
- **MCP Server**: Python-based MCP for Claude integration

## Project Structure

```
agentic-todo/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI application
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── schemas.py       # Pydantic schemas
│   │   ├── database.py      # Database connection
│   │   └── crud.py          # CRUD operations
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── hooks/           # Custom hooks
│   │   ├── types/           # TypeScript types
│   │   └── App.tsx
│   ├── package.json
│   └── Dockerfile
├── mcp-server/
│   ├── server.py            # MCP server implementation
│   ├── requirements.txt
│   └── README.md
├── docker-compose.yml
├── WORKLOG.md
└── README.md
```

## Data Model

### Task Entity

| Field       | Type     | Description                    |
|-------------|----------|--------------------------------|
| id          | Integer  | Primary key, auto-increment    |
| name        | String   | Task name (required)           |
| note        | String   | Optional task description      |
| tags        | String   | Comma-separated tags           |
| created_at  | DateTime | Auto-generated creation date   |
| due_date    | DateTime | Optional due date              |
| completed   | Boolean  | Task completion status         |

## API Endpoints

### RESTful API (FastAPI)

| Method | Endpoint           | Description              |
|--------|--------------------|--------------------------|
| GET    | /tasks             | List all tasks           |
| GET    | /tasks/{id}        | Get a specific task      |
| POST   | /tasks             | Create a new task        |
| PUT    | /tasks/{id}        | Update a task            |
| DELETE | /tasks/{id}        | Delete a task            |
| PATCH  | /tasks/{id}/complete | Toggle task completion |

## MCP Server Tools

The MCP server must expose these tools for Claude integration:

| Tool              | Description                          |
|-------------------|--------------------------------------|
| list_tasks        | List all tasks (with optional filters) |
| get_task          | Get a specific task by ID            |
| add_task          | Create a new task                    |
| update_task       | Update an existing task              |
| complete_task     | Mark a task as complete/incomplete   |
| delete_task       | Delete a task                        |

## Development Phases

### Phase 1: Core Application
1. Set up project structure
2. Create FastAPI backend with SQLite
3. Build reactive React frontend
4. Configure Docker and Docker Compose
5. Test full stack locally

### Phase 2: MCP Integration
1. Create MCP server with all API tools
2. Document MCP configuration for Claude
3. Test MCP tools with Claude Desktop

## Requirements

### Backend Requirements
- FastAPI with async support
- SQLAlchemy for ORM
- Pydantic for validation
- CORS enabled for frontend
- Health check endpoint

### Frontend Requirements
- Modern, visually appealing UI
- Reactive updates (optimistic UI)
- Responsive design
- Clean component architecture
- No authentication needed

### Docker Requirements
- Multi-stage builds for optimization
- Volume mounts for SQLite persistence
- Environment variable configuration
- Health checks for services

## Git Workflow

- Initialize git repository
- Commit at each milestone
- Push to GitHub when phases complete
- Maintain WORKLOG.md with all changes

## Constraints

- Keep it simple - this is a demo
- No authentication required
- SQLite only (no complex DB setup)
- Focus on visual appeal and functionality
- MCP must access all API endpoints

## Success Criteria

1. Docker Compose starts all services
2. Frontend displays and manages tasks
3. Backend persists data to SQLite
4. MCP tools work with Claude Desktop
5. Clean, documented codebase
