#!/usr/bin/env python3
from storage.data_manager import DataManager
from models.user import User
from models.project import Project
from models.task import Task

# Reset counters
User.reset_id_counter()
Project.reset_id_counter()
Task.reset_id_counter()

print("=" * 50)
print("Testing DataManager")
print("=" * 50)

# Test 1: Initialize DataManager
print("\nTest 1: Initialize DataManager")
dm = DataManager()
print(f"Data directory: {dm.data_dir}")

# Test 2: Clear any existing data
print("\nTest 2: Clear existing data")
dm.clear_all_data()

# Test 3: Create sample data
print("\nTest 3: Create sample data")
user1 = User("Greg", "greg@example.com")
user2 = User("Alice", "alice@example.com")

project1 = Project("Portfolio", "Personal website", user_id=1)
project2 = Project("Mobile App", "Task manager", user_id=1)
project3 = Project("Blog", "Tech blog", user_id=2)

task1 = Task("Design UI", project_id=1)
task2 = Task("Write code", project_id=1)
task3 = Task("Deploy", project_id=1)
task4 = Task("Write article", project_id=3)

# Build relationships
user1.add_project(project1)
user1.add_project(project2)
user2.add_project(project3)

project1.add_task(task1)
project1.add_task(task2)
project1.add_task(task3)
project3.add_task(task4)

# Mark some complete
task1.mark_complete()
task2.mark_complete()

users = [user1, user2]

print(f"Created {len(users)} users")
print(f"User 1: {user1}")
print(f"User 2: {user2}")

# Test 4: Save data
print("\nTest 4: Save data to JSON")
dm.save_all(users)

# Test 5: Load data
print("\nTest 5: Load data from JSON")
loaded_users = dm.load_all()

print(f"Loaded {len(loaded_users)} users")
for user in loaded_users:
    print(f"  {user}")
    for project in user.projects:
        print(f"    {project}")
        for task in project.tasks:
            print(f"      {task}")

# Test 6: Verify data integrity
print("\nTest 6: Verify data integrity")
assert len(loaded_users) == 2, "Should load 2 users"
assert loaded_users[0].name == "Greg", "First user should be Greg"
assert len(loaded_users[0].projects) == 2, "Greg should have 2 projects"
assert len(loaded_users[0].get_all_tasks()) == 3, "Greg should have 3 tasks"
assert loaded_users[0].get_all_tasks()[0].completed == True, "First task should be complete"
print("✓ All data integrity checks passed")

# Test 7: Get stats
print("\nTest 7: Get statistics")
stats = dm.get_stats()
print(f"Total users: {stats['users']}")
print(f"Total projects: {stats['projects']}")
print(f"Total tasks: {stats['tasks']}")
print(f"Completed tasks: {stats['completed_tasks']}")
print(f"Incomplete tasks: {stats['incomplete_tasks']}")

# Test 8: Verify ID counters are updated
print("\nTest 8: Verify ID counters after loading")
print(f"Next User ID: {User._id_counter}")
print(f"Next Project ID: {Project._id_counter}")
print(f"Next Task ID: {Task._id_counter}")

# Create new objects to test counters
new_user = User("Charlie", "charlie@example.com")
print(f"New user created with ID: {new_user.id}")

# Test 9: Export to custom file
print("\nTest 9: Export to custom file")
dm.export_to_json(loaded_users, "data/backup.json")

# Test 10: Handle missing files
print("\nTest 10: Handle missing files gracefully")
dm.clear_all_data()
empty_users = dm.load_all()
print(f"Loaded {len(empty_users)} users from empty storage")

print("\n" + "=" * 50)
print("All tests passed!")
print("=" * 50)