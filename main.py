from task_manager import TaskManager  # Import the TaskManager class


def print_menu():
    print("\n--- Task Manager Menu ---")
    print("1. Create a new task")
    print("2. View all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Exit")
    print("-------------------------")

def main():
    manager = TaskManager()

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            # --- Create ---
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            task = manager.create_task(title, description)
            print(f"\n✅ Task created successfully with ID: {task.id}")

        elif choice == '2':
            # --- Read ---
            tasks = manager.read_tasks()
            if not tasks:
                print("\nℹ️ No tasks found. Create one first!")
            else:
                print("\n--- All Tasks ---")
                for task in tasks:
                    print(task)
                    print("-" * 20)

        elif choice == '3':
            # --- Update ---
            try:
                task_id = int(input("Enter task ID to update: "))
                task = manager._find_task_by_id(task_id)
                if task:
                    print(f"Updating Task: {task.title}")
                    print(f"Current Status: {task.status}")
                    
                    title = input("Enter new title (press Enter to keep current): ")
                    description = input("Enter new description (press Enter to keep current): ")
                    status = input("Enter new status (e.g., Completed) (press Enter to keep current): ")

                    manager.update_task(task_id,
                                        title if title else None,
                                        description if description else None,
                                        status if status else None)
                    
                    print(f"\n✅ Task {task_id} updated successfully.")
                else:
                    print(f"\n❌ Error: Task with ID {task_id} not found.")
            except ValueError:
                print("\n❌ Error: Please enter a valid number for the ID.")

        elif choice == '4':
            # --- Delete ---
            try:
                task_id = int(input("Enter task ID to delete: "))
                if manager.delete_task(task_id):
                    print(f"\n✅ Task {task_id} deleted successfully.")
                else:
                    print(f"\n❌ Error: Task with ID {task_id} not found.")
            except ValueError:
                print("\n❌ Error: Please enter a valid number for the ID.")

        elif choice == '5':
            # --- Exit ---
            print("\n👋 Exiting Task Manager. Goodbye!")
            break

        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
