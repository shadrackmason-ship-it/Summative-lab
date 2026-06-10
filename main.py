import argparse
from rich.console import Console

from models.user import User
from services.data_manager import load_data, save_data

console = Console()

users = load_data()


def find_user(name):
    for u in users:
        if u.name == name:
            return u
    return None


def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")

    subparsers = parser.add_subparsers(dest="command", required=True)


    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)

    subparsers.add_parser("list-users")

    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)

    list_projects = subparsers.add_parser("list-projects")
    list_projects.add_argument("--user", required=True)

    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--user", required=True)
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    complete_task = subparsers.add_parser("complete-task")
    complete_task.add_argument("--user", required=True)
    complete_task.add_argument("--project", required=True)
    complete_task.add_argument("--title", required=True)

    args = parser.parse_args()

    # DEBUG (safe to remove later)
    # print("DEBUG:", args)



    if args.command == "add-user":
        if find_user(args.name):
            console.print("User already exists", style="red")
        else:
            users.append(User(args.name))
            save_data(users)
            console.print(f"User '{args.name}' added successfully", style="green")

    elif args.command == "list-users":
        if not users:
            console.print("No users found", style="yellow")
        for u in users:
            console.print(f"- {u.name}")

    elif args.command == "add-project":
        user = find_user(args.user)
        if user:
            user.add_project(args.title)
            save_data(users)
            console.print("Project added successfully", style="green")
        else:
            console.print("User not found", style="red")

    elif args.command == "list-projects":
        user = find_user(args.user)
        if user:
            if not user.projects:
                console.print("No projects found", style="yellow")
            for p in user.projects:
                console.print(f"- {p.title}")
        else:
            console.print("User not found", style="red")

    elif args.command == "add-task":
        user = find_user(args.user)
        if user:
            project = user.get_project(args.project)
            if project:
                project.add_task(args.title)
                save_data(users)
                console.print("Task added successfully", style="green")
            else:
                console.print("Project not found", style="red")
        else:
            console.print("User not found", style="red")

    elif args.command == "complete-task":
        user = find_user(args.user)
        if user:
            project = user.get_project(args.project)
            if project:
                task = project.get_task(args.title)
                if task:
                    task.mark_complete()
                    save_data(users)
                    console.print("Task completed successfully", style="green")
                else:
                    console.print("Task not found", style="red")
            else:
                console.print("Project not found", style="red")
        else:
            console.print("User not found", style="red")


if __name__ == "__main__":
    main()