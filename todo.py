#!/usr/bin/env python3
"""
Simple To-Do List CLI Application
A clean, professional task manager with JSON persistence
"""

import json
import os
from datetime import datetime


class TodoList:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print("⚠️  Warning: tasks.json corrupted. Starting fresh.")
                return []
        return []

    def save_tasks(self):
        """Save tasks to JSON file"""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, description):
        """Add a new task"""
        task = {
            "id": len(self.tasks) + 1,
            "description": description,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task added: '{description}'")

    def view_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print("\n📭 No tasks yet. Add one to get started!\n")
            return

        print("\n" + "=" * 60)
        print("📝 YOUR TO-DO LIST")
        print("=" * 60)
        
        for task in self.tasks:
            status = "✓" if task["done"] else "○"
            task_id = task["id"]
            desc = task["description"]
            print(f"  [{status}] {task_id}. {desc}")
        
        print("=" * 60 + "\n")

    def mark_done(self, task_id):
        """Mark a task as completed"""
        for task in self.tasks:
            if task["id"] == task_id:
                if task["done"]:
                    print(f"ℹ️  Task {task_id} is already marked as done.")
                else:
                    task["done"] = True
                    self.save_tasks()
                    print(f"✓ Task {task_id} marked as done!")
                return
        print(f"❌ Task {task_id} not found.")

    def delete_task(self, task_id):
        """Delete a task by ID"""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                deleted = self.tasks.pop(i)
                # Re-index remaining tasks
                for j, t in enumerate(self.tasks):
                    t["id"] = j + 1
                self.save_tasks()
                print(f"🗑️  Deleted: '{deleted['description']}'")
                return
        print(f"❌ Task {task_id} not found.")

    def show_help(self):
        """Display help menu"""
        print("\n" + "=" * 60)
        print("📚 TO-DO LIST COMMANDS")
        print("=" * 60)
        print("  add <task>       - Add a new task")
        print("  view             - View all tasks")
        print("  done <id>        - Mark task as completed")
        print("  delete <id>      - Delete a task")
        print("  help             - Show this help menu")
        print("  exit             - Exit the application")
        print("=" * 60 + "\n")


def main():
    """Main application loop"""
    todo = TodoList()
    
    print("\n🎯 Welcome to Your To-Do List CLI!")
    print("Type 'help' for available commands.\n")

    while True:
        try:
            command = input("todo> ").strip().lower()

            if not command:
                continue

            parts = command.split(maxsplit=1)
            action = parts[0]

            if action == "exit":
                print("\n👋 Goodbye! Stay productive!\n")
                break

            elif action == "help":
                todo.show_help()

            elif action == "view":
                todo.view_tasks()

            elif action == "add":
                if len(parts) < 2:
                    print("❌ Usage: add <task description>")
                else:
                    todo.add_task(parts[1])

            elif action == "done":
                if len(parts) < 2:
                    print("❌ Usage: done <task_id>")
                else:
                    try:
                        task_id = int(parts[1])
                        todo.mark_done(task_id)
                    except ValueError:
                        print("❌ Task ID must be a number")

            elif action == "delete":
                if len(parts) < 2:
                    print("❌ Usage: delete <task_id>")
                else:
                    try:
                        task_id = int(parts[1])
                        todo.delete_task(task_id)
                    except ValueError:
                        print("❌ Task ID must be a number")

            else:
                print(f"❌ Unknown command: '{action}'. Type 'help' for options.")

        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Goodbye!\n")
            break
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
