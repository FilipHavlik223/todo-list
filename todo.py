tasks = []

def show_tasks():
    print("Seznam úkolů:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")