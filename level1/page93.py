tasks = []

while True:
    print("\n--- To-Do List Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        task = input("Enter new task: ")

        tasks.append({"name": task, "completed": False})

        print("Task added successfully!")

    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")

            for i in range(len(tasks)):
                if tasks[i]["completed"]:
                    status = "Completed"
                else:
                    status = "Pending"

                print(i + 1, ".", tasks[i]["name"], "-", status)

    elif choice == 3:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            task_no = int(input("Enter task number to complete: "))

            if 1 <= task_no <= len(tasks):
                tasks[task_no - 1]["completed"] = True
                print("Task completed successfully!")
            else:
                print("Invalid task number!")

    elif choice == 4:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            task_no = int(input("Enter task number to delete: "))

            if 1 <= task_no <= len(tasks):
                deleted = tasks.pop(task_no - 1)
                print("Deleted task:", deleted["name"])
            else:
                print("Invalid task number!")

    elif choice == 5:
        print("Exiting To-Do List Manager.")
        break

    else:
        print("Invalid choice! Try again.")