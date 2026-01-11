import json
import os
from pathlib import Path
from models.user import User
from models.project import Project
from models.task import Task


class DataManager:
    """Manages persistence of User, Project, and Task data to JSON files."""
    
    def __init__(self, data_dir="data"):
        """
        Initialize DataManager with a data directory.
        
        Args:
            data_dir: String path to the directory for storing JSON files
        """
        self.data_dir = Path(data_dir)
        self.users_file = self.data_dir / "users.json"
        self.projects_file = self.data_dir / "projects.json"
        self.tasks_file = self.data_dir / "tasks.json"
        
        # Create data directory if it doesn't exist
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """Create the data directory if it doesn't exist."""
        try:
            self.data_dir.mkdir(parents=True, exist_ok=True)
            print(f"✓ Data directory ready: {self.data_dir}")
        except Exception as e:
            print(f"✗ Error creating data directory: {e}")
            raise
    
    def save_users(self, users):
        """
        Save a list of User objects to JSON.
        
        Args:
            users: List of User instances
        """
        try:
            data = [user.to_dict() for user in users]
            with open(self.users_file, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"✓ Saved {len(users)} user(s) to {self.users_file}")
        except Exception as e:
            print(f"✗ Error saving users: {e}")
            raise
    
    def load_users(self):
        """
        Load User objects from JSON.
        
        Returns:
            List of User instances (empty list if file doesn't exist)
        """
        if not self.users_file.exists():
            print(f"ℹ No users file found at {self.users_file}")
            return []
        
        try:
            with open(self.users_file, 'r') as f:
                data = json.load(f)
            
            users = [User.from_dict(user_data) for user_data in data]
            
            # Update ID counters based on loaded data
            if users:
                max_user_id = max(user.id for user in users)
                User._id_counter = max_user_id + 1
                
                # Update Project counter
                all_projects = []
                for user in users:
                    all_projects.extend(user.projects)
                if all_projects:
                    max_project_id = max(proj.id for proj in all_projects)
                    Project._id_counter = max_project_id + 1
                
                # Update Task counter
                all_tasks = []
                for user in users:
                    for project in user.projects:
                        all_tasks.extend(project.tasks)
                if all_tasks:
                    max_task_id = max(task.id for task in all_tasks)
                    Task._id_counter = max_task_id + 1
            
            print(f"✓ Loaded {len(users)} user(s) from {self.users_file}")
            return users
        
        except json.JSONDecodeError as e:
            print(f"✗ Error decoding JSON from {self.users_file}: {e}")
            return []
        except Exception as e:
            print(f"✗ Error loading users: {e}")
            return []
    
    def save_all(self, users):
        """
        Save all data (convenience method).
        
        Args:
            users: List of User instances (includes projects and tasks)
        """
        self.save_users(users)
    
    def load_all(self):
        """
        Load all data (convenience method).
        
        Returns:
            List of User instances with nested projects and tasks
        """
        return self.load_users()
    
    def clear_all_data(self):
        """
        Delete all JSON files (use with caution!).
        Useful for testing or resetting the application.
        """
        try:
            if self.users_file.exists():
                self.users_file.unlink()
                print(f"✓ Deleted {self.users_file}")
            
            # Reset ID counters
            User.reset_id_counter()
            Project.reset_id_counter()
            Task.reset_id_counter()
            
            print("✓ All data cleared and counters reset")
        except Exception as e:
            print(f"✗ Error clearing data: {e}")
            raise
    
    def export_to_json(self, users, output_file):
        """
        Export users to a custom JSON file.
        
        Args:
            users: List of User instances
            output_file: String path to output file
        """
        try:
            data = [user.to_dict() for user in users]
            with open(output_file, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"✓ Exported data to {output_file}")
        except Exception as e:
            print(f"✗ Error exporting data: {e}")
            raise
    
    def get_stats(self):
        """
        Get statistics about stored data.
        
        Returns:
            Dictionary with counts of users, projects, tasks
        """
        users = self.load_all()
        
        total_projects = sum(len(user.projects) for user in users)
        total_tasks = sum(len(user.get_all_tasks()) for user in users)
        completed_tasks = sum(
            sum(1 for task in user.get_all_tasks() if task.completed)
            for user in users
        )
        
        return {
            'users': len(users),
            'projects': total_projects,
            'tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'incomplete_tasks': total_tasks - completed_tasks
        }