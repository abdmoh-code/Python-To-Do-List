import json
import os

FILE_PATH = os.path.join(os.path.dirname(__file__), "tasks.json")

def load_tasks():
    
    try:
        with open(FILE_PATH, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        print("No saved tasks found. Starting with an empty list.")
        tasks = []
    except json.JSONDecodeError:
        print("Tasks file corrupted. Starting fresh.")
        tasks = []
    return tasks

def save_tasks(tasks):
    with open(FILE_PATH, "w") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks were added yet.")
        return
    
    print("\nTasks:")
    for i, task in enumerate(tasks, start = 1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['title']} - {status}")

def add_task(tasks):
    title = input("Enter Task Title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    
    task = {
        "title": title,
        "completed": False
    }
    
    tasks.append(task)
    print(f"Task '{title}' added successfully.")

def task_status(tasks):
    if not tasks:
        print("\nNo tasks to mark.")
        return
    
    show_tasks(tasks)

    choice = input("Enter task number to mark as (Complete/Pending): ")
    if not choice.isdigit():
        print("Please enter a valid number.")
        return
    
    index = int(choice) - 1
    if index < 0 or index >= len(tasks):
        print("Number out of range.")
        return
    
    tasks[index]["completed"] = not tasks[index]["completed"]
    status = "Completed" if tasks[index]["completed"] else "Pending"
    print(f"Task '{tasks[index]['title']}' marked as '{status}'.")

def edit_title(tasks):
    if not tasks:
        print("\nNo tasks to edit.")
        return
    
    show_tasks(tasks)

    choice = input("Enter task number to edit: ")
    if not choice.isdigit():
        print("Please enter a valid number.")
        return
    
    index = int(choice) - 1
    if index < 0 or index >= len(tasks):
        print("Number out of range.")
        return
    
    old_title = tasks[index]["title"]
    new_title = input("Enter new title: ").strip()
    if not new_title:
        print("New title cannot be empty.")
        return
    
    tasks[index]["title"] = new_title
    print(f"Task title changed from '{old_title}' to '{new_title}'.")

def delete_task(tasks):
    if not tasks:
        print("\nNo tasks to delete.")
        return
    
    show_tasks(tasks)
    
    choice = input("Enter task number to delete: ")
    if not choice.isdigit():
        print("Invalid input.")
        return
    
    index = int(choice) - 1
    if index < 0 or index >= len(tasks):
        print("Number out of range.")
        return
    
    deleted_task = tasks.pop(index)
    print(f"Task '{deleted_task['title']}' was deleted.")


        
def show_menu():
    tasks = load_tasks()

    while True:
        print("\nTo-Do-List Menu")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Change Task Status")
        print("4. Edit Task Title")
        print("5. Delete Task")
        print("6. Save and Exit")

        choice = input("Choose an option (1-6): ")

        if not choice.isdigit():
            print("Invalid input.")
            continue

        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("Number out of range, please enter 1-6.")
            continue

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            task_status(tasks)

        elif choice == "4":
            edit_title(tasks)

        elif choice == "5":
            delete_task(tasks)

        elif choice == "6":
            save_tasks(tasks)
            print("Saving and exiting...")
            break   

        
show_menu()