class Task:
    """Represents a task within a project."""
    
    # Class attribute: auto-incrementing ID counter
    _id_counter = 1
    
    def __init__(self, title, project_id, completed=False, task_id=None):
        """
        Initialize a new Task.
        
        Args:
            title: String - what needs to be done
            project_id: Integer - ID of the project this task belongs to
            completed: Boolean - completion status (default False)
            task_id: Integer - optional ID (used when loading from storage)
        """
        if task_id is None:
            self.id = Task._id_counter
            Task._id_counter += 1
        else:
            self.id = task_id
            # Update counter if loaded ID is higher
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1
        
        self.title = title
        self.project_id = project_id
        self.completed = completed
    
    def __str__(self):
        """String representation for CLI display."""
        status = "✓" if self.completed else "○"
        return f"[{status}] Task #{self.id}: {self.title}"
    
    def __repr__(self):
        """Developer-friendly representation."""
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed}, project_id={self.project_id})"
    
    def mark_complete(self):
        """Mark this task as completed."""
        self.completed = True
    
    def mark_incomplete(self):
        """Mark this task as incomplete."""
        self.completed = False
    
    def toggle_completion(self):
        """Toggle completion status."""
        self.completed = not self.completed
    
    def to_dict(self):
        """
        Convert Task to dictionary for JSON serialization.
        
        Returns:
            Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'project_id': self.project_id,
            'completed': self.completed
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create a Task instance from a dictionary.
        
        Args:
            data: Dictionary with task data
            
        Returns:
            Task instance
        """
        return cls(
            title=data['title'],
            project_id=data['project_id'],
            completed=data.get('completed', False),
            task_id=data.get('id')
        )
    
    @classmethod
    def reset_id_counter(cls):
        """Reset the ID counter (useful for testing)."""
        cls._id_counter = 1