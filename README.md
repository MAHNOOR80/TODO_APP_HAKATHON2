# Phase I In-Memory Python Todo CLI

A simple command-line Todo application built in Python that stores tasks in memory.

## Overview

This is a console-based Todo application that allows you to:
- Add tasks with titles and optional descriptions
- View all tasks with completion status indicators
- Mark tasks as complete
- Update task titles and descriptions
- Delete tasks
- Exit cleanly

**Phase I Scope**: In-memory storage only (no persistence to disk or database)

## Features

- ✅ Quick task capture with add command
- ✅ Task visibility with list command
- ✅ Task completion tracking
- ✅ Task modification
- ✅ Task deletion
- ✅ Clean session exit

## Requirements

- Python 3.13 or higher
- No external dependencies (uses Python standard library only)

## Setup

### Using uv (recommended)

```bash
# Create virtual environment
uv venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate

# macOS/Linux:
source .venv/bin/activate
```

### Using standard Python

```bash
# Create virtual environment
python3.13 -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate

# macOS/Linux:
source .venv/bin/activate
```

## Running the Application

```bash
python -m src
```

## Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add` | Add a new task | `add` (then follow prompts) |
| `list` | Show all tasks | `list` |
| `complete <id>` | Mark task as complete | `complete 1` |
| `update <id>` | Update task title/description | `update 2` |
| `delete <id>` | Delete a task | `delete 3` |
| `quit` | Exit the application | `quit` |

## Usage Example

```
=== Todo CLI ===
Commands: add, list, update <id>, delete <id>, complete <id>, quit

> add
Title: Buy groceries
Description (optional): Milk, eggs, bread
Task #1 added successfully

> list
1. [ ] Buy groceries

> complete 1
Task #1 marked complete

> list
1. [x] Buy groceries

> quit
Goodbye!
```

## Project Structure

```
src/
├── __main__.py          # Entry point
├── task.py              # Task data model
├── todo_app.py          # Business logic (CRUD operations)
└── cli.py               # CLI interface
```

## Development

See `specs/001-todo-cli/quickstart.md` for developer documentation.

## Architecture

This application follows a three-layer architecture:
- **Data Model** (task.py): Task dataclass
- **Business Logic** (todo_app.py): TodoApp manager with CRUD operations
- **Presentation** (cli.py): CLI menu and user interaction

## Phase I Limitations

- **No persistence**: Data is lost when you exit the application
- **Single user**: No authentication or multi-user support
- **In-memory only**: Tasks stored in RAM during session

## Future Phases

- **Phase II**: File persistence (JSON/SQLite)
- **Phase III**: Unit tests (pytest)
- **Phase IV**: Code quality tools (linting, formatting)

## License

Copyright © 2025. All rights reserved.
