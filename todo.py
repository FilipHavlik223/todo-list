tasks = []

def add(task):
    tasks.append(task)
    print(f"Úkol: '{task}' přidán.")


def show_tasks():
    print("Seznam úkolů:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")