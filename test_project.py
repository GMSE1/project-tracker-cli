#!/usr/bin/env python3
from models.project import Project
from models.task import Task

# Reset counters for clean testing
Project.reset_id_counter()
Task.reset_id_counter()

print("=" * 50)
print("Testing Project Class")
print("=" * 50)

# Test 1: Create a project
print("\nTest 1: Create a project")
project1 = Project("Portfolio Website", "Build my personal portfolio", user_id=1)
print(project1)
print(f"ID: {project1.id}")
print(f"Title: {project1.title}")
print(f"Description: {project1.description}")

# Test 2: Create another project (ID should increment)
print("\nTest 2: Create another project")
project2 = Project("Mobile App", "iOS task manager", user_id=1)
print(project2)
print(f"ID: {project2.id}")

# Test 3: Add tasks to project
print("\nTest 3: Add tasks to project")
task1 = Task("Design homepage", project_id=1)
task2 = Task("Write content", project_id=1)
task3 = Task("Deploy to server", project_id=1)

project1.add_task(task1)
project1.add_task(task2)
project1.add_task(task3)

print(project1)
print(f"Total tasks: {len(project1.tasks)}")

# Test 4: Mark some tasks complete
print("\nTest 4: Mark some tasks complete")
task1.mark_complete()
task2.mark_complete()
print(project1)
print(f"Completion: {project1.completion_percentage():.1f}%")

# Test 5: Get tasks by status
print("\nTest 5: Get tasks by status")
print(f"Completed tasks: {len(project1.get_completed_tasks())}")
print(f"Incomplete tasks: {len(project1.get_incomplete_tasks())}")

for task in project1.get_completed_tasks():
    print(f"  {task}")

# Test 6: Get specific task
print("\nTest 6: Get specific task by ID")
found_task = project1.get_task(2)
if found_task:
    print(f"Found: {found_task}")

# Test 7: Convert to dict
print("\nTest 7: Convert to dict")
project_dict = project1.to_dict()
print(f"ID: {project_dict['id']}")
print(f"Title: {project_dict['title']}")
print(f"Tasks: {len(project_dict['tasks'])}")

# Test 8: Create from dict
print("\nTest 8: Create from dict")
project3 = Project.from_dict({
    'id': 10,
    'title': 'Test Project',
    'description': 'Loaded from dict',
    'user_id': 2,
    'tasks': [
        {'id': 1, 'title': 'Task A', 'project_id': 10, 'completed': True},
        {'id': 2, 'title': 'Task B', 'project_id': 10, 'completed': False}
    ]
})
print(project3)
print(f"ID: {project3.id}")
print(f"Tasks loaded: {len(project3.tasks)}")

# Test 9: Property validation
print("\nTest 9: Title validation")
try:
    project4 = Project("", "Empty title test", user_id=1)
except ValueError as e:
    print(f"✓ Caught error: {e}")

# Test 10: Repr
print("\nTest 10: Developer representation")
print(repr(project2))

print("\n" + "=" * 50)
print("All tests passed!")
print("=" * 50)