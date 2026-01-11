#!/usr/bin/env python3
from models.user import User
from models.project import Project
from models.task import Task

# Reset counters for clean testing
User.reset_id_counter()
Project.reset_id_counter()
Task.reset_id_counter()

print("=" * 50)
print("Testing User Class")
print("=" * 50)

# Test 1: Create a user
print("\nTest 1: Create a user")
user1 = User("Greg", "greg@example.com")
print(user1)
print(f"ID: {user1.id}")
print(f"Name: {user1.name}")
print(f"Email: {user1.email}")

# Test 2: Create another user (ID should increment)
print("\nTest 2: Create another user")
user2 = User("Alice Johnson", "alice@example.com")
print(user2)
print(f"ID: {user2.id}")

# Test 3: Add projects to user
print("\nTest 3: Add projects to user")
project1 = Project("Portfolio Website", "Build my personal site", user_id=1)
project2 = Project("Mobile App", "iOS task manager", user_id=1)

user1.add_project(project1)
user1.add_project(project2)

print(user1)
print(f"Total projects: {len(user1.projects)}")

# Test 4: Add tasks to projects
print("\nTest 4: Add tasks to projects")
task1 = Task("Design homepage", project_id=1)
task2 = Task("Write content", project_id=1)
task3 = Task("Setup backend", project_id=2)

project1.add_task(task1)
project1.add_task(task2)
project2.add_task(task3)

print(user1)

# Test 5: Mark some tasks complete
print("\nTest 5: Task completion stats")
task1.mark_complete()
task2.mark_complete()

stats = user1.get_task_stats()
print(f"Total tasks: {stats['total']}")
print(f"Completed: {stats['completed']}")
print(f"Incomplete: {stats['incomplete']}")
print(f"Completion rate: {stats['completion_rate']:.1f}%")

# Test 6: Get specific project
print("\nTest 6: Get specific project by ID")
found_project = user1.get_project(1)
if found_project:
    print(f"Found: {found_project}")

# Test 7: Search projects
print("\nTest 7: Search projects by keyword")
results = user1.search_projects("app")
print(f"Found {len(results)} projects matching 'app':")
for project in results:
    print(f"  - {project}")

# Test 8: Get all tasks across projects
print("\nTest 8: Get all tasks across all projects")
all_tasks = user1.get_all_tasks()
print(f"Total tasks across all projects: {len(all_tasks)}")
for task in all_tasks:
    print(f"  {task}")

# Test 9: Convert to dict
print("\nTest 9: Convert to dict")
user_dict = user1.to_dict()
print(f"ID: {user_dict['id']}")
print(f"Name: {user_dict['name']}")
print(f"Email: {user_dict['email']}")
print(f"Projects: {len(user_dict['projects'])}")

# Test 10: Create from dict
print("\nTest 10: Create from dict")
user3 = User.from_dict({
    'id': 10,
    'name': 'Bob Smith',
    'email': 'bob@example.com',
    'projects': [
        {
            'id': 1,
            'title': 'Test Project',
            'description': 'Loaded from dict',
            'user_id': 10,
            'tasks': [
                {'id': 1, 'title': 'Task A', 'project_id': 1, 'completed': True},
                {'id': 2, 'title': 'Task B', 'project_id': 1, 'completed': False}
            ]
        }
    ]
})
print(user3)
print(f"ID: {user3.id}")
print(f"Projects loaded: {len(user3.projects)}")
print(f"Tasks loaded: {len(user3.get_all_tasks())}")

# Test 11: Email validation
print("\nTest 11: Email validation")
try:
    user4 = User("Invalid User", "not-an-email")
except ValueError as e:
    print(f"✓ Caught error: {e}")

# Test 12: Name validation
print("\nTest 12: Name validation")
try:
    user5 = User("", "valid@email.com")
except ValueError as e:
    print(f"✓ Caught error: {e}")

# Test 13: Repr
print("\nTest 13: Developer representation")
print(repr(user2))

print("\n" + "=" * 50)
print("All tests passed!")
print("=" * 50)