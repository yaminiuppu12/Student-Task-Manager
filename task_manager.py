
import json
import os

FILE_NAME = "tasks.json"


# Load saved tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a new task
def add_task():
    task = input("Enter your task: ")

    if task.strip() == "":
        print("Task cannot be empty!")
        return

    tasks.append({
        "task": task,
        "completed": False
    })

    save_tasks()
    print("Task added successfully!")


# View all tasks
def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n------ YOUR TASKS ------")

    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['task']} - {status}")


# Mark task as completed
def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Delete a task
def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks()
            print("Deleted:", removed["task"])
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Display task summary
def task_summary():
    completed = sum(1 for task in tasks if task["completed"])
    pending = len(tasks) - completed

    print("\n------ TASK SUMMARY ------")
    print("Total tasks:", len(tasks))
    print("Completed:", completed)
    print("Pending:", pending)


# Main program
tasks = load_tasks()

while True:

    print("\n==============================")
    print("      STUDENT TASK MANAGER")
    print("==============================")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Task Summary")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        task_summary()

    elif choice == "6":
        print("Thank you for using Student Task Manager!")
        break

    else:
        print("Invalid choice! Please try again.")
