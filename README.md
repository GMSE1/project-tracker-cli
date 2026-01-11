# Project Tracker CLI

A Python-based command-line interface application for managing users, projects, and tasks.

## Features

- 👥 User management
- 📁 Project management
- ✅ Task tracking
- 💾 Local data persistence (JSON)
- 🎨 Beautiful CLI output using Rich

## Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
# Add a user
python cli.py add-user --name "Greg" --email "greg@example.com"

# List users
python cli.py list-users

# Add a project
python cli.py add-project --user-id 1 --title "Portfolio" --desc "Build my website"

# List projects
python cli.py list-projects --user-id 1

# Add a task
python cli.py add-task --project-id 1 --title "Design homepage"

# Complete a task
python cli.py complete-task --task-id 1
```

## Project Structure
```
project-tracker-cli/
├── cli.py                 # Main CLI entry point
├── models/                # Data models
│   ├── user.py
│   ├── project.py
│   └── task.py
├── storage/               # Data persistence
│   └── data_manager.py
├── data/                  # JSON storage
└── requirements.txt
```

## Development

Built as part of Flatiron School Python curriculum.