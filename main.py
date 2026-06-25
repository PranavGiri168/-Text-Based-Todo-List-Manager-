# Initialize an empty list to store the tasks
todo_list = []

print("--- Welcome to Your Todo List Manager ---")

# Keep the program running in a loop until the user decides to exit
while True:
    # 1. Display the Menu
    print("\nMENU:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    # 2. Get the user's choice
    choice = input("Choose an option (1-4): ")

    # 3. Handle 'View Tasks'
    if choice == "1":
        if len(todo_list) == 0:
            print("\nYour todo list is empty!")
        else:
            print("\n--- Your Current Tasks ---")
            # Use a for loop with enumerate() to show numbers next to tasks
            for index, task in enumerate(todo_list, start=1):
                print(f"{index}. {task}")

    # 4. Handle 'Add Task'
    elif choice == "2":
        new_task = input("\nEnter the task you want to add: ")
        if new_task.strip() == "":
            print("Task cannot be empty!")
        else:
            todo_list.append(new_task)  # Adds the item to the end of the list
            print(f"'{new_task}' has been added successfully.")

    # 5. Handle 'Delete Task'
    elif choice == "3":
        if len(todo_list) == 0:
            print("\nThere are no tasks to delete.")
        else:
            print("\n--- Current Tasks ---")
            for index, task in enumerate(todo_list, start=1):
                print(f"{index}. {task}")

            # Get the number of the task to delete
            try:
                task_num = int(input("\nEnter the number of the task to delete: "))
                # Check if the number corresponds to an actual item in our list
                if 1 <= task_num <= len(todo_list):
                    # .pop() removes an item using its index.
                    # We subtract 1 because Python lists start counting at 0.
                    removed_task = todo_list.pop(task_num - 1)
                    print(f"'{removed_task}' has been deleted.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    # 6. Handle 'Exit'
    elif choice == "4":
        print("\nGoodbye! Have a productive day!")
        break  # This breaks the while loop and ends the program

    # 7. Handle invalid menu choices
    else:
        print("Invalid choice! Please select a number from 1 to 4.")
