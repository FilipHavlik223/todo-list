tasks = []

def remove_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"Úkol '{removed}' odstraněn.")
    else:
        print("Neplatný index úkolu.")

def add(task):
    tasks.append(task)
    print(f"Úkol: '{task}' přidán.")

def show_tasks():
    print("Seznam úkolů:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")