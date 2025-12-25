"""Command-line interface for the Todo CLI application.

This module provides the interactive menu loop and user input handling.
It calls TodoApp methods and formats output for display.
"""

import sys
from .todo_app import TodoApp


def display_menu() -> None:
    """Display the main menu with available commands.

    Shows the application header and lists all available commands
    for the user to interact with the todo application.
    """
    print("=== Todo CLI ===")
    print("Commands: add, list, update <id>, delete <id>, complete <id>, quit")
    print()


def handle_add(app: TodoApp) -> None:
    """Handle the 'add' command to create a new task.

    Prompts user for title (required) and description (optional),
    then calls app.add_task() and displays success/error message.

    Args:
        app: TodoApp instance to add task to
    """
    # Prompt for title
    title = input("Title: ").strip()

    # Prompt for description (optional)
    description = input("Description (optional): ").strip()

    # Call add_task and display result
    success, message = app.add_task(title, description)
    print(message)


def handle_list(app: TodoApp) -> None:
    """Handle the 'list' command to display all tasks.

    Retrieves tasks from app.list_tasks() and displays them.
    Shows "No tasks found" message if task list is empty.

    Args:
        app: TodoApp instance to retrieve tasks from
    """
    # Get formatted task list
    tasks = app.list_tasks()

    # Display tasks or empty message
    if not tasks:
        print("No tasks found")
    else:
        for task_str in tasks:
            print(task_str)


def handle_complete(app: TodoApp, parts: list[str]) -> None:
    """Handle the 'complete <id>' command to mark a task complete.

    Args:
        app: TodoApp instance to update task in
        parts: Command parts split by whitespace (e.g., ["complete", "1"])
    """
    # Check if task ID provided
    if len(parts) < 2:
        print("Usage: complete <id>")
        return

    # Parse and validate task ID
    try:
        task_id = int(parts[1])
    except ValueError:
        print(f"Invalid task ID: {parts[1]} (must be a number)")
        return

    # Call mark_complete and display result
    success, message = app.mark_complete(task_id)
    print(message)


def handle_update(app: TodoApp, parts: list[str]) -> None:
    """Handle the 'update <id>' command to modify a task.

    Args:
        app: TodoApp instance to update task in
        parts: Command parts split by whitespace (e.g., ["update", "1"])
    """
    # Check if task ID provided
    if len(parts) < 2:
        print("Usage: update <id>")
        return

    # Parse and validate task ID
    try:
        task_id = int(parts[1])
    except ValueError:
        print(f"Invalid task ID: {parts[1]} (must be a number)")
        return

    # Prompt for new title (optional)
    print("Enter new values (press Enter to keep current):")
    new_title_input = input("Title: ").strip()
    new_title = new_title_input if new_title_input else None

    # Prompt for new description (optional)
    new_desc_input = input("Description: ").strip()
    new_desc = new_desc_input if new_desc_input else None

    # Call update_task and display result
    success, message = app.update_task(task_id, title=new_title, description=new_desc)
    print(message)


def handle_delete(app: TodoApp, parts: list[str]) -> None:
    """Handle the 'delete <id>' command to remove a task.

    Args:
        app: TodoApp instance to delete task from
        parts: Command parts split by whitespace (e.g., ["delete", "1"])
    """
    # Check if task ID provided
    if len(parts) < 2:
        print("Usage: delete <id>")
        return

    # Parse and validate task ID
    try:
        task_id = int(parts[1])
    except ValueError:
        print(f"Invalid task ID: {parts[1]} (must be a number)")
        return

    # Call delete_task and display result
    success, message = app.delete_task(task_id)
    print(message)


def run_cli(app: TodoApp) -> None:
    """Run the interactive CLI menu loop.

    Args:
        app: TodoApp instance to manage tasks

    The loop continues until the user enters 'quit' command.
    Exits with code 0 on 'quit' command.
    """
    display_menu()

    # Main command loop
    while True:
        # Get user input
        command = input("> ").strip()

        # Parse command
        if not command:
            continue

        # Split command into parts
        parts = command.split()
        cmd = parts[0].lower()

        # Handle commands
        if cmd == "quit":
            print("Goodbye!")
            sys.exit(0)
        elif cmd == "add":
            handle_add(app)
        elif cmd == "list":
            handle_list(app)
        elif cmd == "complete":
            handle_complete(app, parts)
        elif cmd == "update":
            handle_update(app, parts)
        elif cmd == "delete":
            handle_delete(app, parts)
        else:
            print(f"Unknown command: {cmd}")
            print("Commands: add, list, update <id>, delete <id>, complete <id>, quit")
