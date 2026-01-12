#!/usr/bin/env python3
"""
Agentic Todo MCP Server

This MCP server provides tools to interact with the Agentic Todo API,
allowing Claude to manage tasks through natural language.
"""

import json
import httpx
from typing import Any, Optional
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Configuration
API_BASE_URL = "http://localhost:8000"

# Initialize the MCP server
server = Server("agentic-todo")


def make_request(
    method: str,
    endpoint: str,
    data: Optional[dict] = None,
    params: Optional[dict] = None
) -> dict:
    """Make an HTTP request to the Todo API."""
    url = f"{API_BASE_URL}{endpoint}"

    with httpx.Client(timeout=30.0) as client:
        if method == "GET":
            response = client.get(url, params=params)
        elif method == "POST":
            response = client.post(url, json=data)
        elif method == "PUT":
            response = client.put(url, json=data)
        elif method == "PATCH":
            response = client.patch(url, json=data)
        elif method == "DELETE":
            response = client.delete(url)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")

        response.raise_for_status()
        return response.json() if response.text else {"success": True}


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List all available tools for the Todo API."""
    return [
        Tool(
            name="list_tasks",
            description="List all tasks from the todo list. Can filter by completion status or tag.",
            inputSchema={
                "type": "object",
                "properties": {
                    "completed": {
                        "type": "boolean",
                        "description": "Filter by completion status (true for completed, false for pending)"
                    },
                    "tag": {
                        "type": "string",
                        "description": "Filter tasks by tag"
                    }
                }
            }
        ),
        Tool(
            name="get_task",
            description="Get details of a specific task by its ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "integer",
                        "description": "The ID of the task to retrieve"
                    }
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="add_task",
            description="Create a new task in the todo list.",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "The name/title of the task"
                    },
                    "note": {
                        "type": "string",
                        "description": "Optional note or description for the task"
                    },
                    "tags": {
                        "type": "string",
                        "description": "Comma-separated tags (e.g., 'work, urgent')"
                    },
                    "due_date": {
                        "type": "string",
                        "description": "Due date in ISO format (e.g., '2024-12-31T23:59:59')"
                    }
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="update_task",
            description="Update an existing task's details.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "integer",
                        "description": "The ID of the task to update"
                    },
                    "name": {
                        "type": "string",
                        "description": "New name for the task"
                    },
                    "note": {
                        "type": "string",
                        "description": "New note for the task"
                    },
                    "tags": {
                        "type": "string",
                        "description": "New comma-separated tags"
                    },
                    "due_date": {
                        "type": "string",
                        "description": "New due date in ISO format"
                    }
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="complete_task",
            description="Toggle the completion status of a task (complete/incomplete).",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "integer",
                        "description": "The ID of the task to toggle completion"
                    }
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="delete_task",
            description="Delete a task from the todo list.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "integer",
                        "description": "The ID of the task to delete"
                    }
                },
                "required": ["task_id"]
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Handle tool calls from Claude."""
    try:
        if name == "list_tasks":
            params = {}
            if "completed" in arguments:
                params["completed"] = arguments["completed"]
            if "tag" in arguments:
                params["tag"] = arguments["tag"]

            result = make_request("GET", "/tasks", params=params)
            tasks = result.get("tasks", [])

            if not tasks:
                return [TextContent(type="text", text="No tasks found.")]

            task_list = []
            for task in tasks:
                status = "✓" if task["completed"] else "○"
                tags = f" [{task['tags']}]" if task.get("tags") else ""
                due = f" (due: {task['due_date'][:10]})" if task.get("due_date") else ""
                task_list.append(f"{status} [{task['id']}] {task['name']}{tags}{due}")

            return [TextContent(type="text", text=f"Tasks ({len(tasks)} total):\n" + "\n".join(task_list))]

        elif name == "get_task":
            task_id = arguments["task_id"]
            task = make_request("GET", f"/tasks/{task_id}")

            status = "Completed" if task["completed"] else "Pending"
            response = f"""Task #{task['id']}: {task['name']}
Status: {status}
Note: {task.get('note') or 'None'}
Tags: {task.get('tags') or 'None'}
Due Date: {task.get('due_date', 'None')}
Created: {task['created_at']}"""

            return [TextContent(type="text", text=response)]

        elif name == "add_task":
            data = {"name": arguments["name"]}
            if "note" in arguments:
                data["note"] = arguments["note"]
            if "tags" in arguments:
                data["tags"] = arguments["tags"]
            if "due_date" in arguments:
                data["due_date"] = arguments["due_date"]

            task = make_request("POST", "/tasks", data=data)
            return [TextContent(type="text", text=f"Created task #{task['id']}: {task['name']}")]

        elif name == "update_task":
            task_id = arguments.pop("task_id")
            data = {k: v for k, v in arguments.items() if v is not None}

            task = make_request("PUT", f"/tasks/{task_id}", data=data)
            return [TextContent(type="text", text=f"Updated task #{task['id']}: {task['name']}")]

        elif name == "complete_task":
            task_id = arguments["task_id"]
            task = make_request("PATCH", f"/tasks/{task_id}/complete")
            status = "completed" if task["completed"] else "marked as pending"
            return [TextContent(type="text", text=f"Task #{task['id']} ({task['name']}) has been {status}.")]

        elif name == "delete_task":
            task_id = arguments["task_id"]
            make_request("DELETE", f"/tasks/{task_id}")
            return [TextContent(type="text", text=f"Task #{task_id} has been deleted.")]

        else:
            return [TextContent(type="text", text=f"Unknown tool: {name}")]

    except httpx.HTTPStatusError as e:
        return [TextContent(type="text", text=f"API Error: {e.response.status_code} - {e.response.text}")]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
