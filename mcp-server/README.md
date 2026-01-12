# Agentic Todo MCP Server

This MCP (Model Context Protocol) server allows Claude to interact with the Agentic Todo API.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure the Todo API is running (via Docker Compose or directly).

## Configuration

Add this server to your Claude Desktop configuration file:

### macOS
Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "agentic-todo": {
      "command": "python",
      "args": ["/path/to/agentic-todo/mcp-server/server.py"],
      "env": {}
    }
  }
}
```

### Windows
Edit `%APPDATA%\Claude\claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "agentic-todo": {
      "command": "python",
      "args": ["C:\\path\\to\\agentic-todo\\mcp-server\\server.py"],
      "env": {}
    }
  }
}
```

## Available Tools

| Tool | Description |
|------|-------------|
| `list_tasks` | List all tasks (optionally filter by status or tag) |
| `get_task` | Get details of a specific task |
| `add_task` | Create a new task |
| `update_task` | Update an existing task |
| `complete_task` | Toggle task completion status |
| `delete_task` | Delete a task |

## Usage Examples

Once configured, you can ask Claude things like:

- "Show me all my tasks"
- "Add a task called 'Buy groceries' with tag 'shopping'"
- "Mark task 1 as complete"
- "What's the status of task 3?"
- "Delete task 5"
- "Show me all urgent tasks"

## API Endpoint

By default, the server connects to `http://localhost:8000`. If your API is running on a different host/port, modify the `API_BASE_URL` in `server.py`.
