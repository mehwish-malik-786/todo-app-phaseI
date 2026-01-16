"""
Test suite for ConsoleTodo application.
"""

import sys
import os
# Add src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo_app import TodoApp
from utils import validate_task_data, parse_command_args


def test_add_valid_task():
    """Test adding a valid task."""
    app = TodoApp()
    result = app.add_task("Test task", "Test description")

    assert result["success"] is True
    assert result["task_id"] == 1
    assert result["task"]["title"] == "Test task"
    assert result["task"]["description"] == "Test description"
    assert result["task"]["completed"] is False
    print("[PASS] test_add_valid_task passed")


def test_add_task_without_description():
    """Test adding a task without description."""
    app = TodoApp()
    result = app.add_task("Test task")

    assert result["success"] is True
    assert result["task"]["title"] == "Test task"
    assert result["task"]["description"] == ""
    print("[PASS] test_add_task_without_description passed")


def test_add_task_with_empty_title():
    """Test adding a task with empty title (should fail)."""
    app = TodoApp()
    result = app.add_task("", "Test description")

    assert result["success"] is False
    assert "Title is required" in result["message"]
    print("[PASS] test_add_task_with_empty_title passed")


def test_add_task_with_long_title():
    """Test adding a task with title exceeding 200 characters (should fail)."""
    app = TodoApp()
    long_title = "x" * 201  # 201 characters
    result = app.add_task(long_title, "Test description")

    assert result["success"] is False
    assert "exceeds 200 character limit" in result["message"]
    print("[PASS] test_add_task_with_long_title passed")


def test_validate_task_data():
    """Test the validate_task_data utility function."""
    # Valid task
    result = validate_task_data("Valid title", "Valid description")
    assert result["valid"] is True

    # Empty title
    result = validate_task_data("", "Valid description")
    assert result["valid"] is False

    # Long title
    result = validate_task_data("x" * 201, "Valid description")
    assert result["valid"] is False

    # Long description
    result = validate_task_data("Valid title", "x" * 1001)
    assert result["valid"] is False

    print("[PASS] test_validate_task_data passed")


def test_parse_command_args():
    """Test the parse_command_args utility function."""
    # Test with quoted strings
    result = parse_command_args('"title with spaces" "description with spaces"')
    assert result == ["title with spaces", "description with spaces"]

    # Test with mixed quotes
    result = parse_command_args('title "quoted description"')
    assert result == ["title", "quoted description"]

    # Test with single quotes
    result = parse_command_args("'title with spaces' 'description'")
    assert result == ["title with spaces", "description"]

    print("[PASS] test_parse_command_args passed")


def test_view_tasks():
    """Test viewing tasks."""
    app = TodoApp()
    app.add_task("First task", "Description 1")
    app.add_task("Second task", "Description 2")

    tasks = app.view_tasks()
    assert len(tasks) == 2
    assert tasks[0]["title"] == "First task"
    assert tasks[1]["title"] == "Second task"
    print("[PASS] test_view_tasks passed")


def test_mark_task_complete():
    """Test marking a task as complete."""
    app = TodoApp()
    result = app.add_task("Test task", "Description")
    task_id = result["task_id"]

    # Initially not complete
    assert app.tasks[0].completed is False

    # Mark as complete
    result = app.mark_task_complete(task_id)
    assert result["success"] is True
    assert app.tasks[0].completed is True
    print("[PASS] test_mark_task_complete passed")


if __name__ == "__main__":
    print("Running ConsoleTodo tests...\n")

    test_add_valid_task()
    test_add_task_without_description()
    test_add_task_with_empty_title()
    test_add_task_with_long_title()
    test_validate_task_data()
    test_parse_command_args()
    test_view_tasks()
    test_mark_task_complete()

    print("\n[SUCCESS] All tests passed!")