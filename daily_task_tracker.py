print("Welcome to Daily Task Tracker")

tasks = []

while True:
    task = input("Enter your tasks (type done if you are finished): ").strip()

    if task.lower() == "done":
        break

    if task == "":
        print("Task cannot be empty")
        continue

    tasks.append(task)

if not tasks:
    print("No tasks were added.")
else:
    print("\nYour tasks are:")
    for task in tasks:
        print(f"- {task}")

completed_tasks = []
not_completed_tasks = []

for task in tasks:
    user_input = input(f"Is the {task} completed? ").strip().lower()

    while user_input not in ("yes", "no"):
        user_input = input("Please enter only yes or no: ").strip().lower()

    if user_input == "yes":
        completed_tasks.append(task)
    else:
        not_completed_tasks.append(task)

print("\nCompleted Tasks:")
if completed_tasks:
    for task in completed_tasks:
        print(f"- {task}")
else:
    print("No tasks completed")

print("\nNot Completed Tasks:")
if not_completed_tasks:
    for task in not_completed_tasks:
        print(f"- {task}")
else:
    print("All tasks completed")
