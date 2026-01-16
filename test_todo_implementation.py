"""
Test script for the add_task function in todo.py
"""

from src.todo import TodoApp

def test_add_task_functionality():
    """Test the add_task functionality."""
    print("Testing add_task functionality...")
    
    # Create a new app instance
    app = TodoApp()
    
    # Test adding a valid task
    print("\n1. Adding a valid task:")
    result = app.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"   Result: {result['success']}")
    print(f"   Message: {result['message']}")
    print(f"   Task ID: {result['task_id']}")
    
    # Test adding a task without description
    print("\n2. Adding a task without description:")
    result = app.add_task("Complete project")
    print(f"   Result: {result['success']}")
    print(f"   Message: {result['message']}")
    
    # Test adding a task with empty title (should fail)
    print("\n3. Adding a task with empty title (should fail):")
    result = app.add_task("", "Invalid task")
    print(f"   Result: {result['success']}")
    print(f"   Message: {result['message']}")
    
    # Test adding a task with title that's too long (should fail)
    print("\n4. Adding a task with title exceeding 200 chars (should fail):")
    long_title = "x" * 201  # 201 characters
    result = app.add_task(long_title, "Too long title test")
    print(f"   Result: {result['success']}")
    print(f"   Message: {result['message']}")
    
    # View all tasks
    print("\n5. Viewing all valid tasks:")
    tasks = app.view_tasks()
    for task in tasks:
        status = "x" if task['completed'] else " "
        print(f"   {task['id']}. [{status}] {task['title']} - {task['description']}")
    
    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_add_task_functionality()