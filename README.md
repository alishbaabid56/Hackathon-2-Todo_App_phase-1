# Todo CLI Application

A console-based, in-memory Python Todo application built as part of "The Evolution of Todo: From CLI to Distributed Cloud-Native AI Systems" project.

## Features

- Add new todos
- View all todos with completion status
- Update existing todos
- Delete todos
- Mark todos as complete/incomplete

## Requirements

- Python 3.13+

## Usage

Run the application:

```bash
python main.py
```

Follow the console menu to interact with your todos:
1. Add Todo - Create new todo items
2. View Todos - See all todos with their completion status
3. Update Todo - Modify existing todo text
4. Delete Todo - Remove a todo by ID
5. Mark Todo Complete/Incomplete - Toggle completion status
6. Exit - Quit the application

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo data model and in-memory storage
├── services/
│   └── todo_service.py  # Business logic for todo operations
└── cli/
    └── todo_cli.py      # Console interface and user interaction
```

## Architecture

- **Models Layer**: `Todo` and `TodoList` classes manage data
- **Services Layer**: `TodoService` implements business logic
- **CLI Layer**: `TodoCLI` handles user interaction

## Design Principles

- In-memory storage only (no persistence)
- Clean separation of concerns
- User-friendly console interface
- Comprehensive error handling