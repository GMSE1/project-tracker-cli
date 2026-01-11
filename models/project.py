from models.task import Task

class Project:
    """Represents a project owned by a user."""
    
    # Class attribute: auto-incrementing ID counter
    _id_counter = 1
    
    def __init__(self, title, description, user_id, project_id=None):
        """
        Initialize a new Project.
        
        Args:
            title: String - project name
            description: String - project description
            user_id: Integer - ID of the user who owns this project
            project_id: Integer - optional ID (used when loading from storage)
        """
        if project_id is None:
            self.id = Project._id_counter
            Project._id_counter += 1
        else:
            self.id = project_id
            # Update counter if loaded ID is higher
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1
        
        self._title = title
        self._description = description
        self.user_id = user_id
        self.tasks = []  # List of Task objects
    
    # Property for title with validation
    @property
    def title(self):
        """Get the project title."""
        return self._title
    
    @title.setter
    def title(self, value):
        """Set the project title with validation."""
        if not value or len(value.strip()) == 0:
            raise ValueError("Project title cannot be empty")
        self._title = value.strip()
    
    # Property for description
    @property
    def description(self):
        """Get the project description."""
        return self._description
    
    @description.setter
    def description(self, value):
        """Set the project description."""
        self._description = value.strip() if value else ""
    
    def __str__(self):
        """String representation for CLI display."""
        task_count = len(self.tasks)
        completed_count = sum(1 for task in self.tasks if task.completed)
        return f"Project #{self.id}: {self.title} ({completed_count}/{task_count} tasks complete)"
    
    def __repr__(self):
        """Developer-friendly representation."""
        return f"Project(id={self.id}, title='{self.title}', user_id={self.user_id}, tasks={len(self.tasks)})"
    
    def add_task(self, task):
        """
        Add a task to this project.
        
        Args:
            task: Task instance
        """
        if not isinstance(task, Task):
            raise TypeError("Can only add Task instances")
        if task.project_id != self.id:
            raise ValueError(f"Task project_id ({task.project_id}) doesn't match project ID ({self.id})")
        self.tasks.append(task)
    
    def get_task(self, task_id):
        """
        Get a specific task by ID.
        
        Args:
            task_id: Integer - task ID to find
            
        Returns:
            Task instance or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self):
        """
        Get all tasks in this project.
        
        Returns:
            List of Task instances
        """
        return self.tasks.copy()
    
    def get_completed_tasks(self):
        """
        Get all completed tasks.
        
        Returns:
            List of completed Task instances
        """
        return [task for task in self.tasks if task.completed]
    
    def get_incomplete_tasks(self):
        """
        Get all incomplete tasks.
        
        Returns:
            List of incomplete Task instances
        """
        return [task for task in self.tasks if not task.completed]
    
    def completion_percentage(self):
        """
        Calculate percentage of tasks completed.
        
        Returns:
            Float between 0 and 100
        """
        if len(self.tasks) == 0:
            return 0.0
        completed = sum(1 for task in self.tasks if task.completed)
        return (completed / len(self.tasks)) * 100
    
    def to_dict(self):
        """
        Convert Project to dictionary for JSON serialization.
        
        Returns:
            Dictionary representation of the project
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'user_id': self.user_id,
            'tasks': [task.to_dict() for task in self.tasks]
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create a Project instance from a dictionary.
        
        Args:
            data: Dictionary with project data
            
        Returns:
            Project instance with tasks
        """
        project = cls(
            title=data['title'],
            description=data['description'],
            user_id=data['user_id'],
            project_id=data.get('id')
        )
        
        # Load tasks if present
        if 'tasks' in data:
            for task_data in data['tasks']:
                task = Task.from_dict(task_data)
                project.tasks.append(task)
        
        return project
    
    @classmethod
    def reset_id_counter(cls):
        """Reset the ID counter (useful for testing)."""
        cls._id_counter = 1