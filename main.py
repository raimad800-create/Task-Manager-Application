from task_manager_app.task import Task
from task_manager_app.file_handler import load_tasks, save_tasks
from task_manager_app.input_validator import validate_priority, validate_task_number

def display_menu():
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")


def add_task(tasks):
    name = input("Enter task name: ").strip()
    description = input("Enter description: ").strip()
    priority = None
    while not priority:
        priority = validate_priority(input("Enter priority (High/Medium/Low): "))
    new_task = Task(name, description, priority)
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{name}' added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task.name} | {task.description} | Priority: {task.priority}")


def update_task(tasks):
    if not tasks:
        print("No tasks to update.")
        return
    view_tasks(tasks)
    task_number = validate_task_number(input("Enter task number to update: "), len(tasks))
    if task_number is None:
        return

    task = tasks[task_number]
    new_name = input(f"New name (leave blank to keep '{task.name}'): ").strip()
    new_description = input(f"New description (leave blank to keep '{task.description}'): ").strip()
    new_priority = input(f"New priority (High/Medium/Low or leave blank to keep '{task.priority}'): ").strip()

    if new_name:
        task.name = new_name
    if new_description:
        task.description = new_description
    if new_priority:
        valid_priority = validate_priority(new_priority)
        if valid_priority:
            task.priority = valid_priority

    save_tasks(tasks)
    print(f"Task '{task.name}' updated successfully!")


def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.")
        return
    view_tasks(tasks)
    task_number = validate_task_number(input("Enter task number to delete: "), len(tasks))
    if task_number is None:
        return
    confirm = input(f"Are you sure you want to delete '{tasks[task_number].name}'? (y/n): ").lower()
    if confirm == "y":
        deleted_task = tasks.pop(task_number)
        save_tasks(tasks)
        print(f"Task '{deleted_task.name}' deleted successfully!")
    else:
        print("Deletion cancelled.")


def main():
    tasks = load_tasks()
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()