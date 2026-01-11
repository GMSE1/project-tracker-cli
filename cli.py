#!/usr/bin/env python3
"""
Project Tracker CLI
A command-line interface for managing users, projects, and tasks.
"""

import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint

from storage.data_manager import DataManager
from models.user import User
from models.project import Project
from models.task import Task

# Initialize console for rich output
console = Console()

# Initialize data manager
data_manager = DataManager()


def load_data():
    """Load all data from storage."""
    return data_manager.load_all()


def save_data(users):
    """Save all data to storage."""
    data_manager.save_all(users)


def find_user(users, user_id):
    """Find a user by ID."""
    for user in users:
        if user.id == user_id:
            return user
    return None


def find_project(users, project_id):
    """Find a project by ID across all users."""
    for user in users:
        project = user.get_project(project_id)
        if project:
            return user, project
    return None, None


def find_task(users, task_id):
    """Find a task by ID across all users and projects."""
    for user in users:
        for project in user.projects:
            task = project.get_task(task_id)
            if task:
                return user, project, task
    return None, None, None


# ============================================================================
# COMMAND HANDLERS
# ============================================================================

def cmd_add_user(args):
    """Add a new user."""
    users = load_data()
    
    try:
        user = User(args.name, args.email)
        users.append(user)
        save_data(users)
        
        console.print(f"[green]✓ Created user #{user.id}: {user.name} ({user.email})[/green]")
    except ValueError as e:
        console.print(f"[red]✗ Error: {e}[/red]")
        sys.exit(1)


def cmd_list_users(args):
    """List all users."""
    users = load_data()
    
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return
    
    table = Table(title="All Users", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=6)
    table.add_column("Name", style="green")
    table.add_column("Email", style="blue")
    table.add_column("Projects", justify="right")
    table.add_column("Tasks", justify="right")
    
    for user in users:
        stats = user.get_task_stats()
        table.add_row(
            str(user.id),
            user.name,
            user.email,
            str(len(user.projects)),
            f"{stats['completed']}/{stats['total']}"
        )
    
    console.print(table)


def cmd_add_project(args):
    """Add a new project to a user."""
    users = load_data()
    user = find_user(users, args.user_id)
    
    if not user:
        console.print(f"[red]✗ User #{args.user_id} not found.[/red]")
        sys.exit(1)
    
    try:
        project = Project(args.title, args.desc, user_id=user.id)
        user.add_project(project)
        save_data(users)
        
        console.print(f"[green]✓ Created project #{project.id}: {project.title}[/green]")
    except ValueError as e:
        console.print(f"[red]✗ Error: {e}[/red]")
        sys.exit(1)


def cmd_list_projects(args):
    """List projects for a user."""
    users = load_data()
    
    if args.user_id:
        user = find_user(users, args.user_id)
        if not user:
            console.print(f"[red]✗ User #{args.user_id} not found.[/red]")
            sys.exit(1)
        projects_to_show = user.projects
        title = f"Projects for {user.name}"
    else:
        # Show all projects from all users
        projects_to_show = []
        for user in users:
            projects_to_show.extend(user.projects)
        title = "All Projects"
    
    if not projects_to_show:
        console.print("[yellow]No projects found.[/yellow]")
        return
    
    table = Table(title=title, show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=6)
    table.add_column("Title", style="green")
    table.add_column("Description", style="white")
    table.add_column("Tasks", justify="right")
    table.add_column("Progress", justify="right")
    
    for project in projects_to_show:
        completion = project.completion_percentage()
        table.add_row(
            str(project.id),
            project.title,
            project.description[:50] + "..." if len(project.description) > 50 else project.description,
            f"{len(project.get_completed_tasks())}/{len(project.tasks)}",
            f"{completion:.0f}%"
        )
    
    console.print(table)


def cmd_add_task(args):
    """Add a new task to a project."""
    users = load_data()
    user, project = find_project(users, args.project_id)
    
    if not project:
        console.print(f"[red]✗ Project #{args.project_id} not found.[/red]")
        sys.exit(1)
    
    task = Task(args.title, project_id=project.id)
    project.add_task(task)
    save_data(users)
    
    console.print(f"[green]✓ Created task #{task.id}: {task.title}[/green]")


def cmd_list_tasks(args):
    """List tasks for a project."""
    users = load_data()
    user, project = find_project(users, args.project_id)
    
    if not project:
        console.print(f"[red]✗ Project #{args.project_id} not found.[/red]")
        sys.exit(1)
    
    if not project.tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return
    
    table = Table(title=f"Tasks for '{project.title}'", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=6)
    table.add_column("Status", width=8)
    table.add_column("Title", style="white")
    
    for task in project.tasks:
        status = "[green]✓ Done[/green]" if task.completed else "[yellow]○ Todo[/yellow]"
        table.add_row(
            str(task.id),
            status,
            task.title
        )
    
    console.print(table)


def cmd_complete_task(args):
    """Mark a task as complete."""
    users = load_data()
    user, project, task = find_task(users, args.task_id)
    
    if not task:
        console.print(f"[red]✗ Task #{args.task_id} not found.[/red]")
        sys.exit(1)
    
    task.mark_complete()
    save_data(users)
    
    console.print(f"[green]✓ Marked task #{task.id} as complete: {task.title}[/green]")


def cmd_search_projects(args):
    """Search projects by keyword."""
    users = load_data()
    
    results = []
    for user in users:
        matching = user.search_projects(args.keyword)
        results.extend(matching)
    
    if not results:
        console.print(f"[yellow]No projects found matching '{args.keyword}'[/yellow]")
        return
    
    table = Table(title=f"Search Results for '{args.keyword}'", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", width=6)
    table.add_column("Title", style="green")
    table.add_column("Description", style="white")
    table.add_column("Progress", justify="right")
    
    for project in results:
        completion = project.completion_percentage()
        table.add_row(
            str(project.id),
            project.title,
            project.description[:50] + "..." if len(project.description) > 50 else project.description,
            f"{completion:.0f}%"
        )
    
    console.print(table)


def cmd_stats(args):
    """Show overall statistics."""
    stats = data_manager.get_stats()
    
    panel_content = f"""
[cyan]Users:[/cyan] {stats['users']}
[cyan]Projects:[/cyan] {stats['projects']}
[cyan]Tasks:[/cyan] {stats['tasks']}
[green]Completed:[/green] {stats['completed_tasks']}
[yellow]Incomplete:[/yellow] {stats['incomplete_tasks']}
    """
    
    console.print(Panel(panel_content, title="[bold]Project Tracker Statistics[/bold]", border_style="blue"))


# ============================================================================
# MAIN CLI SETUP
# ============================================================================

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Project Tracker CLI - Manage users, projects, and tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # add-user command
    parser_add_user = subparsers.add_parser('add-user', help='Add a new user')
    parser_add_user.add_argument('--name', required=True, help='User name')
    parser_add_user.add_argument('--email', required=True, help='User email')
    parser_add_user.set_defaults(func=cmd_add_user)
    
    # list-users command
    parser_list_users = subparsers.add_parser('list-users', help='List all users')
    parser_list_users.set_defaults(func=cmd_list_users)
    
    # add-project command
    parser_add_project = subparsers.add_parser('add-project', help='Add a new project')
    parser_add_project.add_argument('--user-id', type=int, required=True, help='User ID')
    parser_add_project.add_argument('--title', required=True, help='Project title')
    parser_add_project.add_argument('--desc', required=True, help='Project description')
    parser_add_project.set_defaults(func=cmd_add_project)
    
    # list-projects command
    parser_list_projects = subparsers.add_parser('list-projects', help='List projects')
    parser_list_projects.add_argument('--user-id', type=int, help='Filter by user ID (optional)')
    parser_list_projects.set_defaults(func=cmd_list_projects)
    
    # add-task command
    parser_add_task = subparsers.add_parser('add-task', help='Add a new task')
    parser_add_task.add_argument('--project-id', type=int, required=True, help='Project ID')
    parser_add_task.add_argument('--title', required=True, help='Task title')
    parser_add_task.set_defaults(func=cmd_add_task)
    
    # list-tasks command
    parser_list_tasks = subparsers.add_parser('list-tasks', help='List tasks for a project')
    parser_list_tasks.add_argument('--project-id', type=int, required=True, help='Project ID')
    parser_list_tasks.set_defaults(func=cmd_list_tasks)
    
    # complete-task command
    parser_complete_task = subparsers.add_parser('complete-task', help='Mark a task as complete')
    parser_complete_task.add_argument('--task-id', type=int, required=True, help='Task ID')
    parser_complete_task.set_defaults(func=cmd_complete_task)
    
    # search-projects command
    parser_search = subparsers.add_parser('search-projects', help='Search projects by keyword')
    parser_search.add_argument('--keyword', required=True, help='Search keyword')
    parser_search.set_defaults(func=cmd_search_projects)
    
    # stats command
    parser_stats = subparsers.add_parser('stats', help='Show overall statistics')
    parser_stats.set_defaults(func=cmd_stats)
    
    # Parse arguments
    args = parser.parse_args()
    
    # Show help if no command provided
    if not args.command:
        parser.print_help()
        sys.exit(0)
    
    # Execute the command
    args.func(args)


if __name__ == "__main__":
    main()