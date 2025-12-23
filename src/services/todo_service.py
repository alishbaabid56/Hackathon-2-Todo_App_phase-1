"""
Business logic for todo operations
"""
from typing import List, Optional
from src.models.todo import TodoList, Todo


class TodoService:
    """Implements business logic for all todo operations"""

    def __init__(self):
        self.todo_list = TodoList()

    def add_todo(self, text: str) -> Todo:
        """Add a new todo"""
        return self.todo_list.add_todo(text)

    def get_all_todos(self) -> List[Todo]:
        """Get all todos"""
        return self.todo_list.get_all_todos()

    def update_todo(self, todo_id: int, new_text: str) -> Optional[Todo]:
        """Update an existing todo"""
        return self.todo_list.update_todo(todo_id, new_text)

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by ID"""
        return self.todo_list.delete_todo(todo_id)

    def mark_todo(self, todo_id: int, completed: bool) -> Optional[Todo]:
        """Mark a todo as complete or incomplete"""
        return self.todo_list.mark_todo(todo_id, completed)