tasks = ["Nakůpit", "Udělat DÚ"]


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


def menu():
    print("=== Správce úkolů ===")
    print("1. Přidat úkol")
    print("2. Zobrazit úkoly")
    print("3. Odstranit úkol")
    print("4. Konec")

    choice = input("Vyber akci (1-5): ")

    if choice == "1":
        task = input("Napiš nový úkol: ")
        add(task)
        menu()
    elif choice == "2":
        show_tasks()
        menu()
    elif choice == "3":
        show_tasks()
        index_input = input("Zadej číslo úkolu k odstranění: ")
        index = int(index_input) - 1
        remove_task(index)
        menu()
    elif choice == "4":
        print("Ukončuji program...")
    else:
        print("Neplatná volba.")
        menu()


menu()
