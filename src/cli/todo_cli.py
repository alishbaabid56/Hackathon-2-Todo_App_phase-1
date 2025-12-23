"""
Console interface for the Todo application
"""
from src.services.todo_service import TodoService


class TodoCLI:
    """Manages console interface and user interaction"""

    def __init__(self):
        self.service = TodoService()

    def run(self):
        """Main application loop"""
        print("🌟" + "✨" * 20 + "🌟")
        print("    Welcome to the Todo CLI Application!    ")
        print("🌟" + "✨" * 20 + "🌟\n")
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ").strip()
            self.handle_choice(choice)

    def display_menu(self):
        """Display the main menu options"""
        print("\n" + "✨" + "="*38 + "✨")
        print("           ✨ TODO CLI APPLICATION ✨")
        print("✨" + "="*38 + "✨")
        print("1️⃣  Add Todo")
        print("2️⃣  View Todos")
        print("3️⃣  Update Todo")
        print("4️⃣  Delete Todo")
        print("5️⃣  Mark Complete/Incomplete")
        print("6️⃣  Exit")
        print("—" * 42)

    def handle_choice(self, choice: str):
        """Handle user menu choice"""
        try:
            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.view_todos()
            elif choice == "3":
                self.update_todo()
            elif choice == "4":
                self.delete_todo()
            elif choice == "5":
                self.mark_todo()
            elif choice == "6":
                print("Goodbye!")
                exit(0)
            else:
                print("Invalid choice. Please enter a number between 1-6.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def add_todo(self):
        """Add a new todo"""
        try:
            print("\n📝" + "—" * 15)
            print("   Add Todo")
            print("—" * 15)
            text = input("Enter todo text: ").strip()
            if not text:
                print("❌ Error: Todo text cannot be empty.")
                print("—" * 15 + "📝\n")
                return

            todo = self.service.add_todo(text)
            print(f"✨ Added todo: {todo}")
            print("—" * 15 + "📝\n")
        except Exception as e:
            print(f"❌ Error adding todo: {e}")

    def view_todos(self):
        """View all todos"""
        try:
            todos = self.service.get_all_todos()
            if not todos:
                print("\n📋" + "—" * 20)
                print("   Your Todos")
                print("—" * 20)
                print("No todos found. 📝")
                print("—" * 20 + "📋\n")
                return

            print("\n📋" + "—" * 20)
            print("   Your Todos")
            print("—" * 20)
            for todo in todos:
                print(f"  {todo}")
            print("—" * 20 + "📋\n")
        except Exception as e:
            print(f"Error viewing todos: {e}")

    def update_todo(self):
        """Update an existing todo"""
        try:
            print("\n✏️" + "—" * 18)
            print("   Update Todo")
            print("—" * 18)
            self.view_todos()
            if not self.service.get_all_todos():
                print("—" * 18 + "✏️\n")
                return

            todo_id_input = input("Enter todo ID to update: ").strip()
            if not todo_id_input:
                print("❌ Error: Todo ID cannot be empty.")
                print("—" * 18 + "✏️\n")
                return

            try:
                todo_id = int(todo_id_input)
            except ValueError:
                print("❌ Error: Please enter a valid number for todo ID.")
                print("—" * 18 + "✏️\n")
                return

            new_text = input("Enter new text: ").strip()
            if not new_text:
                print("❌ Error: Todo text cannot be empty.")
                print("—" * 18 + "✏️\n")
                return

            updated_todo = self.service.update_todo(todo_id, new_text)
            if updated_todo:
                print(f"✏️ Updated todo: {updated_todo}")
            else:
                print(f"❌ Error: Todo with ID {todo_id} not found.")
            print("—" * 18 + "✏️\n")
        except Exception as e:
            print(f"❌ Error updating todo: {e}")

    def delete_todo(self):
        """Delete a todo"""
        try:
            print("\n🗑️" + "—" * 18)
            print("   Delete Todo")
            print("—" * 18)
            self.view_todos()
            if not self.service.get_all_todos():
                print("—" * 18 + "🗑️\n")
                return

            todo_id_input = input("Enter todo ID to delete: ").strip()
            if not todo_id_input:
                print("❌ Error: Todo ID cannot be empty.")
                print("—" * 18 + "🗑️\n")
                return

            try:
                todo_id = int(todo_id_input)
            except ValueError:
                print("❌ Error: Please enter a valid number for todo ID.")
                print("—" * 18 + "🗑️\n")
                return

            if self.service.delete_todo(todo_id):
                print(f"🗑️ Deleted todo with ID {todo_id}.")
            else:
                print(f"❌ Error: Todo with ID {todo_id} not found.")
            print("—" * 18 + "🗑️\n")
        except Exception as e:
            print(f"❌ Error deleting todo: {e}")

    def mark_todo(self):
        """Mark a todo as complete or incomplete"""
        try:
            print("\n✅" + "—" * 25)
            print("   Mark Complete/Incomplete")
            print("—" * 25)
            self.view_todos()
            if not self.service.get_all_todos():
                print("—" * 25 + "✅\n")
                return

            todo_id_input = input("Enter todo ID to mark: ").strip()
            if not todo_id_input:
                print("❌ Error: Todo ID cannot be empty.")
                print("—" * 25 + "✅\n")
                return

            try:
                todo_id = int(todo_id_input)
            except ValueError:
                print("❌ Error: Please enter a valid number for todo ID.")
                print("—" * 25 + "✅\n")
                return

            status_choice = input("Mark as (c)omplete or (i)ncomplete? ").strip().lower()
            if status_choice in ['c', 'complete', 'completed']:
                completed = True
            elif status_choice in ['i', 'incomplete', 'in']:
                completed = False
            else:
                print("❌ Error: Please enter 'c' for complete or 'i' for incomplete.")
                print("—" * 25 + "✅\n")
                return

            marked_todo = self.service.mark_todo(todo_id, completed)
            if marked_todo:
                status = "complete" if completed else "incomplete"
                emoji = "✅" if completed else "○"
                print(f"✅ Marked todo as {status}: [{emoji}] {marked_todo.text}")
            else:
                print(f"❌ Error: Todo with ID {todo_id} not found.")
            print("—" * 25 + "✅\n")
        except Exception as e:
            print(f"❌ Error marking todo: {e}")