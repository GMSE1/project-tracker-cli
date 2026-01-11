from models.project import Project

class User:
    """Represents a user who owns projects."""
    
    # Class attribute: auto-incrementing ID counter
    _id_counter = 1
    
    def __init__(self, name, email, user_id=None):
        """
        Initialize a new User.
        
        Args:
            name: String - user's name
            email: String - user's email address
            user_id: Integer - optional ID (used when loading from storage)
        """
        if user_id is None:
            self.id = User._id_counter
            User._id_counter += 1
        else:
            self.id = user_id
            # Update counter if loaded ID is higher
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1
        
        self._name = name
        self._email = email
        self.projects = []  # List of Project objects
    
    # Property for name with validation
    @property
    def name(self):
        """Get the user's name."""
        return self._name
    
    @name.setter
    def name(self, value):
        """Set the user's name with validation."""
        if not value or len(value.strip()) == 0:
            raise ValueError("User name cannot be empty")
        self._name = value.strip()
    
    # Property for email with basic validation
    @property
    def email(self):
        """Get the user's email."""
        return self._email
    
    @email.setter
    def email(self, value):
        """Set the user's email with basic validation."""
        if not value or '@' not in value:
            raise ValueError("Invalid email address")
        self._email = value.strip().lower()
    
    def __str__(self):
        """String representation for CLI display."""
        project_count = len(self.projects)
        total_tasks = sum(len(project.tasks) for project in self.projects)
        return f"User #{self.id}: {self.name} ({self.email}) - {project_count} projects, {total_tasks} tasks"
    
    def __repr__(self):
        """Developer-friendly representation."""
        return f"User(id={self.id}, name='{self.name}', email='{self.email}', projects={len(self.projects)})"
    
    def add_project(self, project):
        """
        Add a project to this user.
        
        Args:
            project: Project instance
        """
        if not isinstance(project, Project):
            raise TypeError("Can only add Project instances")
        if project.user_id != self.id:
            raise ValueError(f"Project user_id ({project.user_id}) doesn't match user ID ({self.id})")
        self.projects.append(project)
    
    def get_project(self, project_id):
        """
        Get a specific project by ID.
        
        Args:
            project_id: Integer - project ID to find
            
        Returns:
            Project instance or None if not found
        """
        for project in self.projects:
            if project.id == project_id:
                return project
        return None
    
    def get_all_projects(self):
        """
        Get all projects owned by this user.
        
        Returns:
            List of Project instances
        """
        return self.projects.copy()
    
    def search_projects(self, keyword):
        """
        Search projects by keyword in title or description.
        
        Args:
            keyword: String to search for
            
        Returns:
            List of Project instances matching the keyword
        """
        keyword_lower = keyword.lower()
        return [
            project for project in self.projects
            if keyword_lower in project.title.lower() or keyword_lower in project.description.lower()
        ]
    
    def get_all_tasks(self):
        """
        Get all tasks across all projects.
        
        Returns:
            List of Task instances
        """
        all_tasks = []
        for project in self.projects:
            all_tasks.extend(project.tasks)
        return all_tasks
    
    def get_task_stats(self):
        """
        Get statistics about tasks across all projects.
        
        Returns:
            Dictionary with total, completed, and incomplete task counts
        """
        all_tasks = self.get_all_tasks()
        completed = sum(1 for task in all_tasks if task.completed)
        
        return {
            'total': len(all_tasks),
            'completed': completed,
            'incomplete': len(all_tasks) - completed,
            'completion_rate': (completed / len(all_tasks) * 100) if all_tasks else 0.0
        }
    
    def to_dict(self):
        """
        Convert User to dictionary for JSON serialization.
        
        Returns:
            Dictionary representation of the user
        """
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'projects': [project.to_dict() for project in self.projects]
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create a User instance from a dictionary.
        
        Args:
            data: Dictionary with user data
            
        Returns:
            User instance with projects and tasks
        """
        user = cls(
            name=data['name'],
            email=data['email'],
            user_id=data.get('id')
        )
        
        # Load projects if present
        if 'projects' in data:
            for project_data in data['projects']:
                project = Project.from_dict(project_data)
                user.projects.append(project)
        
        return user
    
    @classmethod
    def reset_id_counter(cls):
        """Reset the ID counter (useful for testing)."""
        cls._id_counter = 1