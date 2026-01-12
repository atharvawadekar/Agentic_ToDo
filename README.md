# Agentic Todo

A Dockerized todo application with FastAPI backend, React frontend, and MCP server for Claude AI integration.

## Features

- **Modern UI**: Clean, responsive React frontend with Tailwind CSS
- **RESTful API**: FastAPI backend with SQLite database
- **AI Integration**: MCP server for Claude Desktop integration
- **Docker Ready**: Full Docker Compose orchestration

## Quick Start

### Using Docker Compose

```bash
# Clone and navigate to the project
cd agentic-todo

# Start all services
docker-compose up --build

# Access the app
# Frontend: http://localhost:3000
# API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Local Development

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Task Model

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Auto-generated ID |
| name | String | Task name (required) |
| note | String | Optional description |
| tags | String | Comma-separated tags |
| created_at | DateTime | Creation timestamp |
| due_date | DateTime | Optional due date |
| completed | Boolean | Completion status |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks | List all tasks |
| GET | /tasks/{id} | Get task by ID |
| POST | /tasks | Create task |
| PUT | /tasks/{id} | Update task |
| DELETE | /tasks/{id} | Delete task |
| PATCH | /tasks/{id}/complete | Toggle completion |

## MCP Integration

See [mcp-server/README.md](mcp-server/README.md) for Claude Desktop configuration.

### Available MCP Tools

- `list_tasks` - List all tasks
- `get_task` - Get task details
- `add_task` - Create new task
- `update_task` - Update existing task
- `complete_task` - Toggle completion
- `delete_task` - Remove task

## Project Structure

```
agentic-todo/
├── backend/           # FastAPI application
├── frontend/          # React + Vite + Tailwind
├── mcp-server/        # Claude MCP server
├── docker-compose.yml # Docker orchestration
└── WORKLOG.md         # Development log
```

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic, SQLite
- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS
- **MCP**: Python MCP SDK, httpx
- **Infrastructure**: Docker, Docker Compose, Nginx
