
import task as t

def main():
    t.load_tasks()

    while True:
        print("\n===== TODO APP =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Complete Task")
        print("6. Search Task")
        print("7. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            match choice:

                case 1:
                    name = input("Enter task name: ")
                    description = input("Enter description: ")
                    print(t.add_task(name, description))

                case 2:
                    t.view_tasks()

                case 3:
                    task_id = int(input("Enter task ID: "))
                    name = input("Enter new name: ")
                    description = input("Enter new description: ")
                    print(t.update_task(task_id, name, description))

                case 4:
                    task_id = int(input("Enter task ID: "))
                    print(t.delete_task(task_id))

                case 5:
                    task_id = int(input("Enter task ID: "))
                    print(t.complete_task(task_id))

                case 6:
                    name = input("Enter task name: ")
                    t.search_task(name)

                case 7:
                    print("Thank you! Goodbye!")
                    break

                case _:
                    print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")

if __name__ == "__main__":
    main()