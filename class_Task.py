class Task:
    """A class representing a task with priority and completion status."""

    def __init__(self, title, description, priority, is_completed=False):
        """
        Initialize a new Task instance.

        Args:
            title (str): short title of the task
            description (str): detailed task description
            priority (int): priority level of the task
            is_completed (bool): completion status (defaults to False)
        """
        self.title = title
        self.description = description
        self.priority = priority
        self.is_completed = is_completed

    def mark_completed(self):
        """Mark the task as completed."""
        self.is_completed = True

    def show_task(self):
        """Display formatted information about the task."""
        status = "✓ Completed" if self.is_completed else "o Not completed"
        print(f"{self.title} [Priority: {self.priority}] - {status}")
        print(f"{self.description}")


# Testing
if __name__ == "__main__":
    task1 = Task("Buy groceries", "Eggs, bread, milk", 2)
    task2 = Task("Call curator", "Check schedule, get account number", 1)
    task3 = Task("Relax", "Watch TV, read a book, go for a walk", 3)

    task1.show_task()
    task2.mark_completed()
    task2.show_task()
