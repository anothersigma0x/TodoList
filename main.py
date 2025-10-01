todo_list = []

while True:
    # Mostrar la lista de tareas
    if not todo_list:
        print("Your ToDo list is empty")
    else:
        print("\nYour ToDo list:")
        for index, task in enumerate(todo_list, 1):  # Usar enumerate para índices
            print(f"{index}. {task}")

    # Mostrar opciones
    print("\nOptions:")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Quit")

    # Pedir elección del usuario con validación
    choice = input("Enter your choice (1, 2, or 3): ")
    if choice not in ["1", "2", "3"]:
        print("Invalid choice. Please enter 1, 2, or 3.")
        continue

    if choice == "1":
        # Agregar tarea
        new_task = input("Enter the task: ")
        if new_task.strip():  # Verificar que la tarea no esté vacía
            todo_list.append(new_task)
            print(f"Task '{new_task}' added to the ToDo list")
        else:
            print("Task cannot be empty. Please try again.")

    elif choice == "2":
        # Eliminar tarea
        if not todo_list:
            print("No tasks to remove. The list is empty.")
        else:
            try:
                index = int(input("Enter the task number to remove: "))
                if 1 <= index <= len(todo_list):
                    removed_task = todo_list.pop(index - 1)  # Ajustar índice (base 0)
                    print(f"Task '{removed_task}' removed from the ToDo list")
                else:
                    print(f"Invalid task number. Please enter a number between 1 and {len(todo_list)}.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "3":
        # Salir
        print("Quitting")
        break