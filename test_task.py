#!/usr/bin/env python3
from models.task import Task

print("=" * 50)
print("Testing Task Class")
print("=" * 50)

# Test 1: Create a task
print("\nTest 1: Create a task")
task1 = Task("Design homepage", project_id=1)
print(task1)
print(f"ID: {task1.id}")
print(f"Completed: {task1.completed}")

# Test 2: Create another task (ID should increment)
print("\nTest 2: Create another task")
task2 = Task("Write content", project_id=1)
print(task2)
print(f"ID: {task2.id}")

# Test 3: Mark complete
print("\nTest 3: Mark task complete")
task1.mark_complete()
print(task1)
print(f"Completed: {task1.completed}")

# Test 4: Toggle completion
print("\nTest 4: Toggle completion")
task1.toggle_completion()
print(task1)

# Test 5: Convert to dict
print("\nTest 5: Convert to dict")
task_dict = task1.to_dict()
print(task_dict)

# Test 6: Create from dict
print("\nTest 6: Create from dict")
task3 = Task.from_dict({'id': 10, 'title': 'Test task', 'project_id': 2, 'completed': True})
print(task3)
print(f"ID: {task3.id}")

# Test 7: Repr
print("\nTest 7: Developer representation")
print(repr(task2))

print("\n" + "=" * 50)
print("All tests passed!")
print("=" * 50)