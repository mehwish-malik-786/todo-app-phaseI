"""
Demo script for ConsoleTodo application
Shows the basic functionality of the application
"""

from src.todo_app import TodoApp

def demo():
    print("ConsoleTodo Application Demo")
    print("=" * 30)
    
    # Create a new app instance
    app = TodoApp()
    
    # Add some tasks
    print("\n1. Adding tasks:")
    result1 = app.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"   Result: {result1['message']}")
    
    result2 = app.add_task("Complete project proposal")
    print(f"   Result: {result2['message']}")
    
    result3 = app.add_task("Call dentist", "Schedule annual checkup")
    print(f"   Result: {result3['message']}")
    
    # View all tasks
    print("\n2. Viewing all tasks:")
    tasks = app.view_tasks()
    for task in tasks:
        status = "x" if task['completed'] else " "
        print(f"   {task['id']}. [{status}] {task['title']} - {task['description']}")
    
    # Mark a task as complete
    print("\n3. Marking task as complete:")
    result = app.mark_task_complete(1)
    print(f"   Result: {result['message']}")
    
    # View tasks again to see the change
    print("\n4. Viewing tasks after marking one as complete:")
    tasks = app.view_tasks()
    for task in tasks:
        status = "x" if task['completed'] else " "
        print(f"   {task['id']}. [{status}] {task['title']} - {task['description']}")
    
    # Update a task
    print("\n5. Updating a task:")
    result = app.update_task(2, "Complete ConsoleTodo project", "Finish implementation and test")
    print(f"   Result: {result['message']}")
    
    # View tasks again to see the change
    print("\n6. Viewing tasks after update:")
    tasks = app.view_tasks()
    for task in tasks:
        status = "x" if task['completed'] else " "
        print(f"   {task['id']}. [{status}] {task['title']} - {task['description']}")
    
    # Delete a task
    print("\n7. Deleting a task:")
    result = app.delete_task(3)
    print(f"   Result: {result['message']}")
    
    # View final list
    print("\n8. Final task list:")
    tasks = app.view_tasks()
    if tasks:
        for task in tasks:
            status = "x" if task['completed'] else " "
            print(f"   {task['id']}. [{status}] {task['title']} - {task['description']}")
    else:
        print("   No tasks remaining")
    
    print("\nDemo completed!")

if __name__ == "__main__":
    demo()