"""
Test suite for utils module.
"""

import sys
import os
# Add src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from utils import parse_command_args, validate_task_data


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
    
    # Test with no quotes
    result = parse_command_args('simple argument')
    assert result == ["simple", "argument"]
    
    # Test with mixed quoted and unquoted
    result = parse_command_args('first "second arg" third')
    assert result == ["first", "second arg", "third"]
    
    print("✓ test_parse_command_args passed")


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
    
    # Valid boundary conditions
    result = validate_task_data("x", "x" * 1000)  # Min title, max description
    assert result["valid"] is True
    
    result = validate_task_data("x" * 200, "")  # Max title, empty description
    assert result["valid"] is True
    
    print("✓ test_validate_task_data passed")


if __name__ == "__main__":
    print("Running utils tests...\n")
    
    test_parse_command_args()
    test_validate_task_data()
    
    print("\n✓ All utils tests passed!")