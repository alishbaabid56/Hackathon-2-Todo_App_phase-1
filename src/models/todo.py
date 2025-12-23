"""
Todo data model and in-memory storage manager
"""
from typing import List, Optional


class Todo:
    """Represents a single todo item"""

    def __init__(self, id: int, text: str, completed: bool = False):
        self.id = id
        self.text = text
        self.completed = completed

    def __str__(self) -> str:
        status = "✅" if self.completed else "○"
        return f"[{status}] {self.id}. {self.text}"


class TodoList:
    """Manages collection of todos in-memory"""

    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id = 1

    def add_todo(self, text: str) -> Todo:
        """Add a new todo to the list"""
        todo = Todo(id=self._next_id, text=text, completed=False)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get_all_todos(self) -> List[Todo]:
        """Get all todos in the list"""
        return self._todos.copy()

    def update_todo(self, todo_id: int, new_text: str) -> Optional[Todo]:
        """Update the text of an existing todo"""
        for todo in self._todos:
            if todo.id == todo_id:
                todo.text = new_text
                return todo
        return None

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by ID"""
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[i]
                return True
        return False

    def mark_todo(self, todo_id: int, completed: bool) -> Optional[Todo]:
        """Mark a todo as complete or incomplete"""
        for todo in self._todos:
            if todo.id == todo_id:
                todo.completed = completed
                return todo
        return None