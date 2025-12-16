# 📝 To-Do List CLI

A simple, professional command-line task manager built with Python. Features JSON persistence, clean architecture, and an intuitive interface.

## ✨ Features

- ✅ Add tasks with timestamps
- 📋 View all tasks with completion status
- ✓ Mark tasks as done
- 🗑️ Delete tasks
- 💾 Automatic JSON file persistence
- 🎨 Clean, emoji-enhanced interface

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher

### Installation

1. Clone this repository or download the files
2. Navigate to the project directory:
   ```bash
   cd todo-cli
   ```

### Usage

Run the application:
```bash
python todo.py
```

Or make it executable (Linux/Mac):
```bash
chmod +x todo.py
./todo.py
```

## 📚 Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add <task>` | Add a new task | `add Buy groceries` |
| `view` | View all tasks | `view` |
| `done <id>` | Mark task as completed | `done 1` |
| `delete <id>` | Delete a task | `delete 2` |
| `help` | Show help menu | `help` |
| `exit` | Exit the application | `exit` |

## 💡 Example Session

```
todo> add Buy groceries
✅ Task added: 'Buy groceries'

todo> add Write project documentation
✅ Task added: 'Write project documentation'

todo> view
============================================================
📝 YOUR TO-DO LIST
============================================================
  [○] 1. Buy groceries
  [○] 2. Write project documentation
============================================================

todo> done 1
✓ Task 1 marked as done!

todo> view
============================================================
📝 YOUR TO-DO LIST
============================================================
  [✓] 1. Buy groceries
  [○] 2. Write project documentation
============================================================

todo> delete 1
🗑️  Deleted: 'Buy groceries'

todo> exit
👋 Goodbye! Stay productive!
```

## 📁 File Structure

```
todo-cli/
├── todo.py       # Main application
├── tasks.json    # Task storage (auto-created)
└── README.md     # Documentation
```

## 🛠️ Technical Details

### Architecture

- **Object-Oriented Design**: Uses a `TodoList` class for clean separation of concerns
- **JSON Persistence**: Tasks are automatically saved to `tasks.json`
- **Error Handling**: Graceful handling of corrupted files and invalid inputs
- **REPL Interface**: Interactive command loop for smooth user experience

### Data Structure

Each task is stored as a dictionary:
```python
{
  "id": 1,
  "description": "Task description",
  "done": false,
  "created_at": "2024-12-16 10:30:00"
}
```

## 🎯 Learning Outcomes

This project teaches:

- ✅ **Python Basics**: Functions, classes, data structures
- ✅ **File I/O**: Reading and writing JSON files
- ✅ **Error Handling**: Try-except blocks, input validation
- ✅ **CLI Design**: User input, command parsing, feedback
- ✅ **Code Organization**: Clean structure, documentation
- ✅ **Git Workflow**: Version control best practices

## 🚀 Future Enhancements

Ideas for extending this project:

- [ ] Add task priority levels
- [ ] Implement task categories/tags
- [ ] Add due dates and reminders
- [ ] Search and filter functionality
- [ ] Export tasks to different formats
- [ ] Add task editing capability
- [ ] Implement undo/redo functionality
- [ ] Add statistics (completed vs pending)

## 📝 License

This is a learning project - feel free to use and modify as you wish!

## 🤝 Contributing

This is a personal learning project, but suggestions are welcome!

---

**Happy Coding! 🎉**
