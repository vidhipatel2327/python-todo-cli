import json

tasks = []
session_history = []

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

def load_tasks():
    global tasks

    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)

    except FileNotFoundError:
        tasks = []

def show_menu():
    print("\n========================")
    print("       TO-DO LIST")
    print("========================")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Clear Tasks")
    print("6. Show Menu")
    print("7. Exit")

def add_task():
    task = input("Enter a new task: ").strip()

    if task == "":
        print("Task cannot be empty.")
        return

    tasks.append({"task": task, "completed": False})
    session_history.append(f'Added: "{task}"')
    save_tasks()
    print(f'Added: "{task}"')

def view_tasks():
    if len(tasks) == 0:
        print("\nYour to-do list is empty.")
        return

    print("\n================================")
    print("          YOUR TASKS")
    print("================================")

    print("\nTO DO")
    print("--------------------------------")

    has_todo = False

    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(f"{index}. {task['task']}")
            has_todo = True

    if not has_todo:
        print("No tasks to complete.")

    print("\nCOMPLETED")
    print("--------------------------------")

    has_completed = False

    for index, task in enumerate(tasks, start=1):
        if task["completed"]:
            print(f"{index}. {task['task']}")
            has_completed = True

    if not has_completed:
        print("No completed tasks.")

def complete_task():
    if len(tasks) == 0:
        print("There are no tasks to complete.")
        return

    view_tasks()

    try:
        task_number = int(input("\nEnter the task number: "))

        if 1 <= task_number <= len(tasks):
            selected_task = tasks[task_number - 1]

            if selected_task["completed"]:
                reopen = input(
                    f'"{selected_task["task"]}" is already completed. '
                    "Move it back to your To Do list? (yes/no): "
                ).strip().lower()

                if reopen == "yes":
                    selected_task["completed"] = False
                    session_history.append(
                        f'Reopened: "{selected_task["task"]}"'
                    )
                    save_tasks()
                    print(f'Reopened: "{selected_task["task"]}"')

                elif reopen == "no":
                    print("Task left as completed.")

                else:
                    print("Invalid response. Task left as completed.")

            else:
                selected_task["completed"] = True
                session_history.append(
                    f'Completed: "{selected_task["task"]}"'
                )
                save_tasks()
                print(f'Completed: "{selected_task["task"]}"')

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    if len(tasks) == 0:
        print("There are no tasks to delete.")
        return

    view_tasks()

    try:
        task_number = int(input("\nEnter the task number to delete: "))

        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            session_history.append(
               f'Deleted: "{deleted_task["task"]}"'
            )
            save_tasks()
            print(f'Deleted: "{deleted_task["task"]}"')

        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def clear_tasks():
    if len(tasks) == 0:
        print("Your to-do list is already empty.")
        return

    confirm = input(
        "Are you sure you want to clear all tasks? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        cleared_count = len(tasks)
        tasks.clear()
        
        save_tasks()
        print(f"Cleared {cleared_count} task(s).")

    elif confirm == "no":
        print("Clear cancelled.")

    else:
        print("Invalid response. No tasks were cleared.")

def show_session_summary():
    print("\n================================")
    print("         SESSION SUMMARY")
    print("================================")

    added_count = 0
    completed_count = 0
    reopened_count = 0
    deleted_count = 0

    for action in session_history:
        if action.startswith("Added:"):
            added_count += 1
        elif action.startswith("Completed:"):
            completed_count += 1
        elif action.startswith("Reopened:"):
            reopened_count += 1
        elif action.startswith("Deleted:"):
            deleted_count += 1

    remaining_count = 0

    for task in tasks:
        if not task["completed"]:
            remaining_count += 1

    print(f"\nTasks added:       {added_count}")
    print(f"Tasks completed:   {completed_count}")
    print(f"Tasks reopened:    {reopened_count}")
    print(f"Tasks deleted:     {deleted_count}")
    print(f"Tasks remaining:   {remaining_count}")

    print("\nREMAINING TASKS")
    print("--------------------------------")

    remaining_tasks = [
        task["task"] for task in tasks
        if not task["completed"]
    ]

    if len(remaining_tasks) == 0:
        print("No remaining tasks!")
    else:
        for task in remaining_tasks:
            print(f"- {task}")

    print("\nSee you next time!")

load_tasks()
show_menu()

while True:
    choice = input("\nChoose an option: ").strip()

    if choice == "1":
     view_tasks()

    elif choice == "2":
     add_task()

    elif choice == "3":
     complete_task()

    elif choice == "4":
     delete_task()

    elif choice == "5":
     clear_tasks()

    elif choice == "6":
     show_menu()

    elif choice == "7":
     show_session_summary()
     break

    else:
     print("Invalid option. Please choose a number from 1 to 7.")

