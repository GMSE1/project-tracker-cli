# Project Tracker CLI

A Python-based command-line interface application for managing users, projects, and tasks with beautiful terminal output.

## Features

- 👥 **User Management** - Create and manage users with email validation
- 📁 **Project Management** - Organize projects with descriptions and progress tracking  
- ✅ **Task Tracking** - Create, complete, and track tasks within projects
- 💾 **Data Persistence** - All data saved locally in JSON format
- 🎨 **Beautiful CLI** - Rich formatting with tables, colors, and progress indicators
- 🔍 **Search** - Find projects by keyword across all users
- 📊 **Statistics** - View overall progress and completion rates

## Technologies Used

- **Python 3** - Core programming language
- **argparse** - Command-line argument parsing
- **rich** - Beautiful terminal formatting
- **JSON** - Data persistence
- **OOP** - Classes with properties, inheritance, and relationships

## Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd project-tracker-cli
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Usage

### User Management
```bash
# Add a new user
python cli.py add-user --name "Greg" --email "greg@example.com"

# List all users
python cli.py list-users
```

### Project Management
```bash
# Add a project
python cli.py add-project --user-id 1 --title "Portfolio Website" --desc "Build my personal site"

# List all projects
python cli.py list-projects

# List projects for specific user
python cli.py list-projects --user-id 1

# Search projects by keyword
python cli.py search-projects --keyword "website"
```

### Task Management
```bash
# Add a task to a project
python cli.py add-task --project-id 1 --title "Design homepage"

# List tasks for a project
python cli.py list-tasks --project-id 1

# Mark a task as complete
python cli.py complete-task --task-id 1
```

### Statistics
```bash
# View overall statistics
python cli.py stats
```

### Help
```bash
# View all available commands
python cli.py --help

# View help for specific command
python cli.py add-user --help
```

## Project Structure
```
project-tracker-cli/
├── cli.py                      # Main CLI entry point with argparse
├── models/                     # Data models
│   ├── __init__.py
│   ├── user.py                # User class with projects
│   ├── project.py             # Project class with tasks
│   └── task.py                # Task class with completion status
├── storage/                    # Data persistence layer
│   ├── __init__.py
│   └── data_manager.py        # JSON file I/O operations
├── data/                       # JSON storage (gitignored)
│   ├── users.json             # User data
│   └── backup.json            # Backup exports
├── tests/                      # Test files
│   ├── test_task.py
│   ├── test_project.py
│   ├── test_user.py
│   └── test_data_manager.py
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── .gitignore                 # Git ignore rules
```

## Architecture

### Class Hierarchy
```
User
├── id (auto-increment)
├── name (validated)
├── email (validated)
└── projects: List[Project]

Project
├── id (auto-increment)
├── title (validated property)
├── description
├── user_id (foreign key)
└── tasks: List[Task]

Task
├── id (auto-increment)
├── title
├── completed (boolean)
└── project_id (foreign key)
```

### Key Features

- **Auto-incrementing IDs** - Class attributes manage unique identifiers
- **Properties & Validation** - Input validation using `@property` decorators
- **JSON Serialization** - `to_dict()` and `from_dict()` class methods
- **Relationships** - Users own Projects, Projects contain Tasks
- **Error Handling** - Try-except blocks for file operations
- **Rich Output** - Tables, panels, and colored terminal output

## Example Workflow
```bash
# 1. Create users
python cli.py add-user --name "Greg" --email "greg@example.com"
python cli.py add-user --name "Alice" --email "alice@example.com"

# 2. Create projects
python cli.py add-project --user-id 1 --title "Portfolio" --desc "Personal website"
python cli.py add-project --user-id 1 --title "Blog" --desc "Tech articles"

# 3. Add tasks
python cli.py add-task --project-id 1 --title "Design UI"
python cli.py add-task --project-id 1 --title "Write code"
python cli.py add-task --project-id 1 --title "Deploy"

# 4. Complete tasks
python cli.py complete-task --task-id 1
python cli.py complete-task --task-id 2

# 5. View progress
python cli.py list-projects --user-id 1
python cli.py list-tasks --project-id 1
python cli.py stats
```

## Development

### Running Tests
```bash
# Run individual test files
python test_task.py
python test_project.py
python test_user.py
python test_data_manager.py
```

### Data Location

All data is stored in the `data/` directory as JSON files. To reset:
```bash
python -c "from storage.data_manager import DataManager; DataManager().clear_all_data()"
```

## Requirements

- Python 3.6+
- rich (for CLI formatting)

## Future Enhancements

- Task due dates and priorities
- User authentication
- Export to CSV/Excel
- Task filtering and sorting
- Project templates
- Collaborative features

## Author

**Greg**  
Flatiron School - Python Object-Oriented Programming Lab  
January 2026

## License

Educational project - Flatiron School Curriculum