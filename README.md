# ConsoleTodo

A simple console-based todo application built with Python.

## Features

- Add tasks with titles and optional descriptions
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (no database required)

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Setup

1. Clone or download this repository
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   uv sync
   ```
4. Activate the virtual environment:
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the Application

```bash
python src/main.py
```

## Available Commands

- `add "title" "optional description"` - Add a new task
- `view` - View all tasks
- `update <id> "new title" "optional new description"` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show available commands
- `quit` - Exit the application

## Example Usage

```
> add "Buy groceries" "Milk, eggs, bread"
Task added successfully with ID: 1

> add "Complete project proposal"
Task added successfully with ID: 2

> view
1. [ ] Buy groceries - Milk, eggs, bread
2. [ ] Complete project proposal

> complete 1
Task 1 marked as complete

> view
1. [x] Buy groceries - Milk, eggs, bread
2. [ ] Complete project proposal

> quit
```

## Development

To run tests:
```bash
python -m pytest tests/
```

To check code style:
```bash
python -m flake8 src/
```

## Architecture

This application follows the principles outlined in the project constitution:

- Python 3.13+ standard
- Clean code & PEP8 compliance
- Structured project organization with /src directory
- AI-assisted development
- In-memory storage using Python lists/dictionaries
- Console-based interface
- UV for dependency management