<!--
Sync Impact Report:
Version change: 2.0.0 -> 1.0.0 (major update - reverting to console app focus)
Modified principles: All principles (console app transition)
Added sections: Console-based architecture, Python 3.13+ standard, in-memory storage, modular code organization
Removed sections: Full-stack web architecture, Next.js/FastAPI stack, authentication, monorepo structure
Templates requiring updates: .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: Update related templates to reflect console app tech stack
-->

# ConsoleTodo Constitution

## Core Principles

### I. Console-Based Application Architecture
The application must be built as a console-based application with a command-line interface. This architecture enables simplicity, portability, and ease of use without requiring a graphical interface or web browser.

### II. Python 3.13+ Standard
The application must be built using Python 3.13 or higher to leverage the latest language features, performance improvements, and security updates. All code must follow PEP8 standards for consistency and readability.

### III. In-Memory Storage
The application must use in-memory storage (Python lists and dictionaries) for task persistence during runtime. This approach ensures simplicity and avoids the complexity of external databases for a lightweight console application.

### IV. Modular Code Organization
The application must follow a modular code structure with clear separation of concerns. Core functionality should be organized in appropriate modules under the `/src` directory with proper imports and dependencies.

### V. AI-Assisted Development with Validation
Only AI-assisted code generation is permitted (Claude Code, Qwen Code, or similar tools). All code must be validated for correctness, security, and adherence to the project principles. Manual coding without AI assistance is discouraged.

### VI. User-Focused Command Interface
The application must provide a clear, intuitive command-line interface with named commands for all operations. Users must be able to understand and use the application without extensive documentation.

### VII. Input Validation and Error Handling
The application must implement robust input validation and error handling to prevent crashes and provide helpful error messages. All user inputs must be validated before processing.

### VIII. Comprehensive Testing Strategy
The application must have comprehensive test coverage including unit tests for individual functions and integration tests for command workflows. Automated testing must be part of the development workflow.

## Additional Constraints

### Technology Stack
- Language: Python 3.13+
- Package Manager: uv
- Testing: pytest
- Linting: flake8
- Formatting: black
- Runtime: Standard Python interpreter

### Project Structure
```
consoletodo/
├── main.py
├── pyproject.toml
├── README.md
├── src/
│   ├── __init__.py
│   ├── todo.py
│   ├── todo_app.py
│   └── utils.py
├── tests/
├── specs/
│   ├── feature-specs/
│   └── architecture/
└── .gitignore
```

### Testing Requirements
Comprehensive unit and integration tests must be implemented to validate all functionality. Tests must cover all commands, edge cases, and error conditions. The CI/CD pipeline must run all tests before accepting changes.

## Development Workflow

### Code Generation Process
1. Define requirements in natural language
2. Use AI tools to generate Python code following PEP8 standards
3. Validate generated code for security and correctness
4. Add comprehensive tests for new functionality
5. Commit changes with descriptive messages

### Quality Gates
- All code must pass PEP8 compliance checks
- All tests must pass before committing
- Code must be validated for security vulnerabilities
- Core functionality must be demonstrated working
- Proper error handling must be implemented

## Running the Application

### Setup Instructions
1. Ensure Python 3.13+ and uv are installed
2. Navigate to the project directory
3. Install dependencies: `uv sync`
4. Run the application: `python main.py`

### Usage
The application provides a console-based interface:
- Commands: add, view, update, delete, complete, incomplete
- Input: Quoted strings for titles and descriptions with proper escaping
- Validation: All inputs are validated before processing
- Navigation: Simple command prompts with clear feedback

## Governance

This constitution governs all development activities for the ConsoleTodo project. All contributors must comply with these principles. Amendments to this constitution require explicit approval and documentation of the changes and their rationale.

Version: 1.0.0 | Ratified: 2026-01-16 | Last Amended: 2026-01-17