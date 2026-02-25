# MCP Sample FastAPI Application

A sample FastAPI application designed for MCP (Model Context Protocol) integration.

## Features

- FastAPI with modern async/await patterns
- Task management REST API
- Docker and Docker Compose support
- Health check endpoints
- Comprehensive API documentation (Swagger UI)

## Project Structure

```
project-mcp/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Container image definition
├── docker-compose.yml     # Multi-container setup
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## Quick Start

### Local Development

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```

3. **Access the API:**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Docker

1. **Build and run with Docker Compose:**
   ```bash
   docker compose up
   ```

2. **Access the API:**
   - http://localhost:8000

## API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /tasks` - List all tasks
- `GET /tasks/{task_id}` - Get a specific task
- `POST /tasks` - Create a new task
- `PUT /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task

## Development

- Main branch: Production-ready code
- Dev branch: Development branch for new features
