"""
ConsoleTodo Application
Main entry point for the console-based todo application.
"""

from src.todo import TodoApp


def main():
    """Main function to run the ConsoleTodo application."""
    print("Welcome to ConsoleTodo!")
    print("Type 'help' for available commands or 'quit' to exit.")
    
    app = TodoApp()
    
    while True:
        try:
            command_input = input("\n> ").strip()
            
            if not command_input:
                continue
            
            # Parse the command
            parts = command_input.split(' ', 1)
            command = parts[0].lower()
            
            # Handle the command
            if command == 'quit':
                print("Goodbye!")
                break
            elif command == 'help':
                show_help()
            elif command == 'add':
                if len(parts) > 1:
                    # For simplicity in this initial version, we'll handle add differently
                    # The full parsing will be handled by the todo_app
                    app.handle_command(command_input)
                else:
                    print("Usage: add \"title\" \"optional description\"")
            else:
                # Pass other commands to the app
                app.handle_command(command_input)
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


def show_help():
    """Display help information for available commands."""
    help_text = """
Available commands:
  add "title" "optional description"  - Add a new task
  view                              - View all tasks
  update <id> "new title" "optional new description" - Update a task
  delete <id>                       - Delete a task
  complete <id>                     - Mark task as complete
  incomplete <id>                   - Mark task as incomplete
  help                              - Show this help message
  quit                              - Exit the application
"""
    print(help_text)


if __name__ == "__main__":
    main()