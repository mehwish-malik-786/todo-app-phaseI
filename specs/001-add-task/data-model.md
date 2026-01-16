# Data Model: ConsoleTodo Application

## Task Entity

Represents a single todo item in the ConsoleTodo application.

### Fields
- **id** (integer, required): Unique identifier for the task
  - Auto-generated using incremental counter
  - Starts at 1 and increases with each new task
- **title** (string, required): Task title
  - Length: 1-200 characters (enforced by validation)
  - Cannot be empty or null
- **description** (string, optional): Detailed task description
  - Length: 0-1000 characters (enforced by validation)
  - Can be empty or null
- **completed** (boolean, required): Completion status
  - Default value: False
  - True if task is completed, False otherwise

### Relationships
- Part of a TaskList collection

### Validation Rules
- Title must be between 1 and 200 characters inclusive
- Description must be between 0 and 1000 characters inclusive
- ID must be unique within the TaskList
- Completed status must be a boolean value

## TaskList Entity

Collection of Task entities stored in memory.

### Fields
- **tasks** (list of Task objects, required): The collection of tasks
  - Implemented as a Python list
  - Maintains order of insertion
  - Provides methods for CRUD operations

### Operations
- Add a new Task to the list
- Retrieve a Task by ID
- Update a Task by ID
- Delete a Task by ID
- List all Tasks
- Mark a Task as complete/incomplete by ID