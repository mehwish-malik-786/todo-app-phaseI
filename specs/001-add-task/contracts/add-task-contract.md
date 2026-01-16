# API Contract: Add Task Function

## Function Signature
```python
def add_task(title: str, description: str = "") -> dict:
    """
    Adds a new task to the task list.
    
    Args:
        title (str): The task title (1-200 characters)
        description (str, optional): The task description (0-1000 characters)
        
    Returns:
        dict: Result dictionary containing:
            - 'success' (bool): True if task was added successfully
            - 'task_id' (int): The unique ID assigned to the new task (if successful)
            - 'message' (str): Confirmation or error message
            - 'task' (dict, optional): The created task object (if successful)
    """
```

## Input Validation
- Title must be between 1 and 200 characters (inclusive)
- Description must be between 0 and 1000 characters (inclusive)
- If validation fails, return success=False with appropriate error message

## Expected Behavior
1. Validates input parameters
2. Creates a new task with unique ID
3. Adds task to the in-memory task list
4. Returns success response with task details

## Success Response
```json
{
    "success": true,
    "task_id": 1,
    "message": "Task added successfully",
    "task": {
        "id": 1,
        "title": "Sample task",
        "description": "Sample description",
        "completed": false
    }
}
```

## Error Response
```json
{
    "success": false,
    "message": "Error: Title is required and must be 1-200 characters"
}
```

## Example Usage
```python
result = add_task("Buy groceries", "Milk, eggs, bread")
if result['success']:
    print(f"Task created with ID: {result['task_id']}")
else:
    print(f"Error: {result['message']}")
```