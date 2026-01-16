"""
Todo Module
Implements the core functionality for the ConsoleTodo application.
"""

from typing import Dict, List, Optional
import sys
import os

# Add the src directory to the path to import utils
sys.path.append(os.path.join(os.path.dirname(__file__)))
from utils import parse_command_args, validate_task_data


class Task:
    """Represents a single task in the ConsoleTodo application."""
    
    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
    
    def to_dict(self) -> Dict:
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }
    
    def __str__(self) -> str:
        """String representation of the task."""
        status = "x" if self.completed else " "
        return f"{self.id}. [{status}] {self.title} - {self.description}"


class TodoApp:
    """Main application class for ConsoleTodo."""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1
    
    def add_task(self, title: str, description: str = "") -> Dict:
        """
        Add a new task to the application.
        
        Args:
            title (str): The task title (1-200 characters)
            description (str, optional): The task description (0-1000 characters)
            
        Returns:
            dict: Result dictionary containing success status and task details
        """
        # Validate input
        validation_result = validate_task_data(title, description)
        if not validation_result["valid"]:
            return {
                "success": False,
                "message": validation_result["message"]
            }
        
        # Create new task
        task = Task(self.next_id, title, description, False)
        self.tasks.append(task)
        
        # Increment ID for next task
        self.next_id += 1
        
        # Print confirmation message
        print(f"Task added successfully with ID: {task.id}")
        
        return {
            "success": True,
            "task_id": task.id,
            "message": f"Task added successfully with ID: {task.id}",
            "task": task.to_dict()
        }
    
    def view_tasks(self) -> List[Dict]:
        """Return a list of all tasks as dictionaries."""
        return [task.to_dict() for task in self.tasks]
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Dict:
        """Update an existing task."""
        task = self.get_task(task_id)
        if not task:
            return {
                "success": False,
                "message": f"Task with ID {task_id} not found"
            }
        
        # Use existing values if not provided
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description
        
        # Validate the new data
        validation_result = validate_task_data(new_title, new_description)
        if not validation_result["valid"]:
            return {
                "success": False,
                "message": validation_result["message"]
            }
        
        # Update the task
        task.title = new_title
        task.description = new_description
        
        return {
            "success": True,
            "message": f"Task {task_id} updated successfully",
            "task": task.to_dict()
        }
    
    def delete_task(self, task_id: int) -> Dict:
        """Delete a task by ID."""
        task = self.get_task(task_id)
        if not task:
            return {
                "success": False,
                "message": f"Task with ID {task_id} not found"
            }
        
        self.tasks.remove(task)
        return {
            "success": True,
            "message": f"Task {task_id} deleted successfully"
        }
    
    def mark_task_complete(self, task_id: int) -> Dict:
        """Mark a task as complete."""
        task = self.get_task(task_id)
        if not task:
            return {
                "success": False,
                "message": f"Task with ID {task_id} not found"
            }
        
        task.completed = True
        return {
            "success": True,
            "message": f"Task {task_id} marked as complete"
        }
    
    def mark_task_incomplete(self, task_id: int) -> Dict:
        """Mark a task as incomplete."""
        task = self.get_task(task_id)
        if not task:
            return {
                "success": False,
                "message": f"Task with ID {task_id} not found"
            }
        
        task.completed = False
        return {
            "success": True,
            "message": f"Task {task_id} marked as incomplete"
        }
    
    def handle_command(self, command_input: str) -> Dict:
        """Parse and execute a command from user input."""
        # Parse the command
        parts = command_input.strip().split(' ', 1)
        command = parts[0].lower()
        
        if command == 'add':
            if len(parts) < 2:
                return {"success": False, "message": "Usage: add \"title\" \"optional description\""}
            
            args = parse_command_args(parts[1])
            if len(args) < 1:
                return {"success": False, "message": "Title is required"}
            
            title = args[0]
            description = args[1] if len(args) > 1 else ""
            
            return self.add_task(title, description)
        
        elif command == 'view':
            tasks_list = self.view_tasks()
            if not tasks_list:
                print("No tasks found.")
            else:
                for task in tasks_list:
                    t = Task(task['id'], task['title'], task['description'], task['completed'])
                    print(t)
            return {"success": True, "message": f"Displayed {len(tasks_list)} tasks"}
        
        elif command == 'update':
            if len(parts) < 2:
                return {"success": False, "message": "Usage: update <id> \"new title\" \"optional new description\""}
            
            args = parse_command_args(parts[1])
            if len(args) < 2:
                return {"success": False, "message": "Usage: update <id> \"new title\" \"optional new description\""}
            
            try:
                task_id = int(args[0])
            except ValueError:
                return {"success": False, "message": "Task ID must be a number"}
            
            new_title = args[1]
            new_description = args[2] if len(args) > 2 else ""
            
            return self.update_task(task_id, new_title, new_description)
        
        elif command == 'delete':
            if len(parts) < 2:
                return {"success": False, "message": "Usage: delete <id>"}
            
            args = parse_command_args(parts[1])
            if len(args) < 1:
                return {"success": False, "message": "Task ID is required"}
            
            try:
                task_id = int(args[0])
            except ValueError:
                return {"success": False, "message": "Task ID must be a number"}
            
            return self.delete_task(task_id)
        
        elif command in ['complete', 'incomplete']:
            if len(parts) < 2:
                return {"success": False, "message": f"Usage: {command} <id>"}
            
            args = parse_command_args(parts[1])
            if len(args) < 1:
                return {"success": False, "message": "Task ID is required"}
            
            try:
                task_id = int(args[0])
            except ValueError:
                return {"success": False, "message": "Task ID must be a number"}
            
            if command == 'complete':
                return self.mark_task_complete(task_id)
            else:
                return self.mark_task_incomplete(task_id)
        
        else:
            return {"success": False, "message": f"Unknown command: {command}. Type 'help' for available commands."}


def add_task(title: str, description: str = "") -> Dict:
    """
    Standalone function to add a task (for direct usage).
    
    Args:
        title (str): The task title (1-200 characters)
        description (str, optional): The task description (0-1000 characters)
        
    Returns:
        dict: Result dictionary containing success status and task details
    """
    # For this standalone function, we'll create a temporary TodoApp instance
    # In a real application, you'd likely have a shared instance
    app = TodoApp()
    return app.add_task(title, description)