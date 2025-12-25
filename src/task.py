"""Task data model for the Todo CLI application.

This module defines the Task entity using a dataclass for type safety and
minimal boilerplate. Tasks represent individual todo items with an ID, title,
optional description, and completion status.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique task identifier (auto-incremented by TodoApp)
        title: Task title (required, non-empty)
        description: Optional task description
        completed: Task completion status (default: False)
    """

    id: int
    title: str
    description: str
    completed: bool = False

    def __str__(self) -> str:
        """Return formatted string representation of the task.

        Format: {id}. [{status}] {title}
        where status is 'x' for completed tasks, ' ' for incomplete tasks.

        Returns:
            Formatted task string for display in CLI
        """
        status = "x" if self.completed else " "
        return f"{self.id}. [{status}] {self.title}"
