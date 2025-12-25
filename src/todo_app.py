"""Business logic for the Todo CLI application.

This module provides the TodoApp manager class that handles all CRUD operations
for tasks. It maintains in-memory task storage and ensures ID uniqueness and
validation.
"""

from typing import Optional
from .task import Task


class TodoApp:
    """Manages todo tasks with CRUD operations.

    This class encapsulates all business logic for task management, including
    adding, listing, updating, deleting, and marking tasks as complete. All
    methods return tuple[bool, str] for error handling.

    Attributes:
        _tasks: Internal list of Task objects
        _next_id: Auto-incrementing ID counter (never reused)
    """

    def __init__(self) -> None:
        """Initialize TodoApp with empty task list and ID counter."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> tuple[bool, str]:
        """Add a new task to the task list.

        Args:
            title: Task title (required, must be non-empty)
            description: Optional task description (default: empty string)

        Returns:
            tuple[bool, str]: (success, message)
            - (True, "Task #{id} added successfully") on success
            - (False, "Title cannot be empty") if title is empty/whitespace

        Side effects:
            - Creates new Task with auto-incremented ID
            - Appends task to _tasks list
            - Increments _next_id counter
        """
        # Validate title is non-empty
        if not title or not title.strip():
            return False, "Title cannot be empty"

        # Create task with auto-incremented ID
        task_id = self._next_id
        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip(),
            completed=False
        )

        # Append to task list
        self._tasks.append(task)

        # Increment ID counter (never reused)
        self._next_id += 1

        return True, f"Task #{task_id} added successfully"

    def list_tasks(self) -> list[str]:
        """Return formatted list of all tasks.

        Returns:
            list[str]: List of formatted task strings
            - Each string in format: "{id}. [{status}] {title}"
            - Empty list if no tasks exist
            - Status is 'x' for completed, ' ' for incomplete

        Note:
            Uses Task.__str__() for formatting each task
        """
        # Handle empty task list
        if not self._tasks:
            return []

        # Format each task using __str__ method
        return [str(task) for task in self._tasks]

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Args:
            task_id: Task ID to retrieve

        Returns:
            Task object if found, None otherwise

        Note:
            Helper method used by update, delete, and mark_complete
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_complete(self, task_id: int) -> tuple[bool, str]:
        """Mark a task as complete.

        Args:
            task_id: ID of task to mark complete

        Returns:
            tuple[bool, str]: (success, message)
            - (True, "Task #{id} marked complete") on success
            - (True, "Task #{id} already complete") if already complete (idempotent)
            - (False, "Task #{id} not found") if ID doesn't exist

        Side effects:
            - Sets task.completed = True if task exists and not already complete
        """
        # Get task by ID
        task = self.get_task(task_id)

        # Handle task not found
        if task is None:
            return False, f"Task #{task_id} not found"

        # Idempotency check - already complete
        if task.completed:
            return True, f"Task #{task_id} already complete"

        # Mark task as complete
        task.completed = True
        return True, f"Task #{task_id} marked complete"

    def update_task(
        self, task_id: int, title: Optional[str] = None, description: Optional[str] = None
    ) -> tuple[bool, str]:
        """Update a task's title and/or description.

        Args:
            task_id: ID of task to update
            title: New title (None to keep current, empty string NOT allowed)
            description: New description (None to keep current, empty string allowed)

        Returns:
            tuple[bool, str]: (success, message)
            - (True, "Task #{id} updated successfully") on success
            - (False, "Task #{id} not found") if ID doesn't exist
            - (False, "Title cannot be empty") if title is empty/whitespace
            - (False, "No changes specified") if both title and description are None

        Side effects:
            - Updates task.title if title provided
            - Updates task.description if description provided
        """
        # Get task by ID
        task = self.get_task(task_id)

        # Handle task not found
        if task is None:
            return False, f"Task #{task_id} not found"

        # Check if any changes specified
        if title is None and description is None:
            return False, "No changes specified"

        # Validate title if provided
        if title is not None and (not title or not title.strip()):
            return False, "Title cannot be empty"

        # Update task fields
        if title is not None:
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True, f"Task #{task_id} updated successfully"

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        """Delete a task from the task list.

        Args:
            task_id: ID of task to delete

        Returns:
            tuple[bool, str]: (success, message)
            - (True, "Task #{id} deleted successfully") on success
            - (False, "Task #{id} not found") if ID doesn't exist

        Side effects:
            - Removes task from _tasks list
            - Does NOT reuse the ID (uses _next_id counter)

        Note:
            Deleted IDs are never reused. Next task will use _next_id,
            which continues incrementing regardless of deletions.
        """
        # Get task by ID
        task = self.get_task(task_id)

        # Handle task not found
        if task is None:
            return False, f"Task #{task_id} not found"

        # Remove task from list
        self._tasks.remove(task)

        return True, f"Task #{task_id} deleted successfully"
