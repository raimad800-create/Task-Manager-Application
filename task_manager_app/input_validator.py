def validate_priority(priority):
    valid_priorities = ["High", "Medium", "Low"]
    if priority.capitalize() in valid_priorities:
        return priority.capitalize()
    print("Invalid priority. Please enter High, Medium, or Low.")
    return None


def validate_task_number(task_number, total_tasks):
    if not task_number.isdigit():
        print("Invalid input. Please enter a numeric value.")
        return None
    task_index = int(task_number) - 1
    if 0 <= task_index < total_tasks:
        return task_index
    print("Invalid task number.")
    return None