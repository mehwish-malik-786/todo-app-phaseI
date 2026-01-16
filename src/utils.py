"""
Utils Module
Contains utility functions for the ConsoleTodo application.
"""

import re
from typing import List


def parse_command_args(input_str: str) -> List[str]:
    """
    Parse command arguments that may contain quoted strings.
    
    Args:
        input_str (str): The input string containing arguments
        
    Returns:
        List[str]: A list of parsed arguments
    """
    # This regex finds quoted strings or sequences of non-space characters
    pattern = r'"([^"]*)"|\'([^\']*)\'|(\S+)'
    matches = re.findall(pattern, input_str)
    
    # Each match is a tuple of 3 groups, only one will be non-empty
    args = [match[0] or match[1] or match[2] for match in matches]
    
    return args


def validate_task_data(title: str, description: str = "") -> dict:
    """
    Validate task data according to the feature specification.
    
    Args:
        title (str): The task title
        description (str): The task description
        
    Returns:
        dict: Validation result with 'valid' flag and optional 'message'
    """
    # Validate title
    if not title or len(title) < 1:
        return {
            "valid": False,
            "message": "Error: Title is required and must be at least 1 character"
        }
    
    if len(title) > 200:
        return {
            "valid": False,
            "message": f"Error: Title exceeds 200 character limit ({len(title)} characters)"
        }
    
    # Validate description
    if len(description) > 1000:
        return {
            "valid": False,
            "message": f"Error: Description exceeds 1000 character limit ({len(description)} characters)"
        }
    
    return {
        "valid": True,
        "message": "Valid"
    }


def format_task_display(task: dict) -> str:
    """
    Format a task for display in the console.
    
    Args:
        task (dict): The task dictionary
        
    Returns:
        str: Formatted task string
    """
    status = "x" if task.get("completed", False) else " "
    title = task.get("title", "")
    description = task.get("description", "")
    
    return f"{task.get('id', '?')}. [{status}] {title} - {description}"