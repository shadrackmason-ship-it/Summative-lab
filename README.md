# Project Management CLI

A command-line tool for managing users, projects, and tasks.

## Installation

pip install -r requirements.txt

## Commands

Add User

python main.py add-user --name "Alex"

List Users

python main.py list-users

Add Project

python main.py add-project --user "Alex" --title "Website"

Add Task

python main.py add-task --project "Website" --title "Build Homepage"

## Testing

pytest