import argparse
import sys
import os
import json

TASKS_FILE = "tasks.json"
name = "TaskMaster"
version = "1.0.0"

# ansi codes i learnt from java
GREEN = "\033[32m"
RED = "\033[31m"
BLUE = "\033[34m"
RESET = "\033[0m"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return json.load(file)
    
def save_task(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=2)

def nukeDaTasks(tasks):
    for task in tasks:
        print(f"Deleting: {task['task']}")
    save_task([])
    print(f"{RED}↑ All of these tasks have been deleted{RESET}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("task", type=str, nargs="?", help="Task to add")
    parser.add_argument("-c", "--complete", type=int, help="Mark a task as complete by ID")
    parser.add_argument("-d", "--delete", type=int, help="Delete a task by ID")
    parser.add_argument("-v", "--version", action="version", help="Show the version of the CLI", version=f"{name} {version}")
    parser.add_argument("-cl", "--clear", action="store_true", help="Delete all tasks")
    parser.add_argument("-l", "--list", help="List all tasks", action="store_true")

    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    if args.list:
        tasks = load_tasks()
        if not tasks:
            print("Your to-do list is empty! Add a task to get started.")
        for task in tasks:
            status = "x" if task["done"] else " "
            print(f"[{status}] {task['id']}: {task['task']}")
        sys.exit(0)

    elif args.complete:
        tasks = load_tasks()
        for task in tasks:
            if task["id"] == args.complete:
                task["done"] = True
                save_task(tasks)
                print(f"{GREEN}Task {args.complete} marked as complete{RESET}")
                break

    elif args.delete:
        tasks = load_tasks()
        new_tasks = []
        for task in tasks:
            if task["id"] != args.delete:
                new_tasks.append(task)
        
        save_task(new_tasks)
        print(f"{RED}Task with ID of {args.delete} deleted{RESET}")

    elif args.clear:
        tasks = load_tasks()
        count = len(tasks)
        if count == 0:
            print("You have 0 tasks, there's nothing to clear.")
        elif count == 1:
            confirm = input("Are you sure you want to delete 1 task? (y/n): ")
            if confirm.lower() == 'y':
                nukeDaTasks(tasks)
        else:
            confirm = input(f"Are you sure you want to delete {count} tasks? (y/n): ")
            if confirm.lower() == 'y':
                nukeDaTasks(tasks)

    elif args.task:
        tasks = load_tasks()
        if len(tasks) == 0:
            new_id = 1
        else:
            new_id = tasks[-1]["id"] + 1
        
        tasks.append({"id": new_id, "task": args.task, "done": False})
        save_task(tasks)
        print(f"{BLUE}Task {args.task} added with ID of {new_id}{RESET}")

if __name__ == "__main__":
    main()