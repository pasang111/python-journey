
# Empty list to store tasks
tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    # Get user's choice
    choice = input("Enter your choice: ")

    # Add a new task
    if choice == "1":
        task = input("Enter a task to do: ")

        if task.strip() == "":
            print("Task cannot be empty.")
        else:
            tasks.append(task)
            print("Task added successfully!")

    # View all tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    # Remove a task
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

            # Ask which task to remove
            try:
                number = int(input("Enter task number to remove: "))

                if number >= 1 and number <= len(tasks):
                    removed = tasks.pop(number - 1)
                    print("Task removed:", removed)
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    # Exit the program
    elif choice == "4":
        print("Goodbye!")
        break

    # Handle invalid choices
    else:
        print("Invalid choice. Please try again.")
