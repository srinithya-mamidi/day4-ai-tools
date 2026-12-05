# To-Do List
# Tasks live in a list while the program is running.
# Each task is a dictionary with a description and a completed flag.

tasks = []


def display_tasks():
    """Print every task with a number and a status."""
    # An empty list has nothing to number, so say so.
    if len(tasks) == 0:
        print("No tasks yet.")
        return

    # People count from 1, so add 1 to the list index.
    for index, task in enumerate(tasks):
        if task["completed"]:
            status = "completed"
        else:
            status = "pending"
        print(f"{index + 1}. {task['description']} [{status}]")


def add_task():
    """Ask for a description and append a new pending task."""
    description = input("Enter a task: ").strip()

    # A blank line is not a task.
    if description == "":
        print("Please type a task.")
        return

    task = {
        "description": description,
        "completed": False,
    }
    tasks.append(task)
    print("Task added.")
    display_tasks()


def mark_task_completed():
    """Ask for a task number and mark that task completed."""
    display_tasks()

    # There is nothing to complete when the list is empty.
    if len(tasks) == 0:
        return

    choice = input("Enter the task number to complete: ").strip()

    # A word or a blank line is not a task number.
    try:
        number = int(choice)
    except ValueError:
        print("That task number is not in the list.")
        return

    # Printed numbers start at 1. The list index starts at 0.
    index = number - 1
    if index < 0 or index >= len(tasks):
        print("That task number is not in the list.")
        return

    tasks[index]["completed"] = True
    print("Task marked as completed.")
    display_tasks()


def show_menu():
    """Print the menu choices."""
    print()
    print("To-Do List")
    print("1. Add a task")
    print("2. Display all tasks")
    print("3. Mark a task as completed")
    print("4. Exit")


def main():
    """Show the menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Choose 1, 2, 3, or 4: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_tasks()
        elif choice == "3":
            mark_task_completed()
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            # Any other text stays on the menu and does not change the list.
            print("Please choose 1, 2, 3, or 4.")


main()