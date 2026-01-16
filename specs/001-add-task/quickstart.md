# Quickstart Guide: ConsoleTodo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup
1. Clone or download the ConsoleTodo project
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