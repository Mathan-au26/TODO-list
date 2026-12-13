tasks = []

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                task = {
                    "name": data[0],
                    "description": data[1],
                    "status": data[2]
                }

                tasks.append(task)

    except FileNotFoundError:
        return None

def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(
                task["name"] + "|" +
                task["description"] + "|" +
                task["status"] + "\n"
            )

def add_task(name, description):
    task = {
        "name": name,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks()

    return "Task added successfully!"

def view_tasks():
    if not tasks:
        print("No tasks available")
        return

    for i in range(len(tasks)):
        print("\nTask ID:", i + 1)
        print("Name:", tasks[i]["name"])
        print("Description:", tasks[i]["description"])
        print("Status:", tasks[i]["status"])

def update_task(task_id, name, description):
    if task_id >= 1 and task_id <= len(tasks):
        tasks[task_id - 1]["name"] = name
        tasks[task_id - 1]["description"] = description

        save_tasks()
        return "Task updated successfully!"

    return "Invalid Task ID"

def delete_task(task_id):
    if task_id >= 1 and task_id <= len(tasks):
        tasks.pop(task_id - 1)

        save_tasks()
        return "Task deleted successfully!"

    return "Invalid Task ID"

def complete_task(task_id):
    if task_id >= 1 and task_id <= len(tasks):
        tasks[task_id - 1]["status"] = "Completed"

        save_tasks()
        return "Task completed successfully!"

    return "Invalid Task ID"

def search_task(name):
    for task in tasks:
        if name.lower() in task["name"].lower():
            print(task)
            return

    print("Task not found")