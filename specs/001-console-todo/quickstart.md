# Quickstart: Phase I - Console Todo Application

**Feature**: [001-console-todo](spec.md)
**Date**: 2025-12-30

## Overview

This guide provides instructions for running and testing the Phase I console Todo application.

---

## Prerequisites

- Python 3.11 or higher installed
- Command-line terminal (Windows Command Prompt, PowerShell, Terminal, etc.)
- No external package installations required

---

## Installation

No installation required. The application is a single Python file with no external dependencies.

---

## Running the Application

### Step 1: Navigate to Project Directory

```bash
cd path/to/Todo-App
```

### Step 2: Run the Application

```bash
python todo_app.py
```

Or with Python 3:

```bash
python3 todo_app.py
```

### Step 3: You Should See

```
Welcome to your Todo App – manage your tasks simply and efficiently.

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
6. Exit

Enter your choice (1-6):
```

---

## Usage Examples

### Example 1: Adding Tasks

```
Enter your choice (1-6): 1
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
Task added successfully.
```

### Example 2: Viewing Tasks

```
Enter your choice (1-6): 2

Task List:
[1] [Incomplete] Buy groceries

Press Enter to continue...
```

### Example 3: Updating a Task

```
Enter your choice (1-6): 3
Enter task ID to update: 1
Current details:
  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Incomplete

Enter new title (or press Enter to keep current): Buy weekly groceries
Enter new description (or press Enter to keep current):
Task updated successfully.
```

### Example 4: Marking a Task Complete

```
Enter your choice (1-6): 5
Enter task ID to toggle status: 1
Task marked as Complete.
```

### Example 5: Viewing Completed Tasks

```
Enter your choice (1-6): 2

Task List:
[1] [Complete] Buy weekly groceries

Press Enter to continue...
```

### Example 6: Deleting a Task

```
Enter your choice (1-6): 4
Enter task ID to delete: 1
Are you sure you want to delete this task? (y/n): y
Task deleted successfully.
```

### Example 7: Empty Task List

```
Enter your choice (1-6): 2

No tasks available.

Press Enter to continue...
```

---

## Error Handling Examples

### Invalid Menu Selection

```
Enter your choice (1-6): abc
Error: Invalid selection. Please enter a number between 1 and 6.

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
6. Exit

Enter your choice (1-6):
```

### Invalid Task ID

```
Enter your choice (1-6): 3
Enter task ID to update: 99
Error: Task with ID 99 not found. Please try again.
```

### Empty Task Title

```
Enter your choice (1-6): 1
Enter task title:
Error: Title cannot be empty. Please try again.
```

---

## Keyboard Shortcuts

| Action | Key | Description |
|---------|------|-------------|
| Submit input | Enter | Confirms your input |
| Skip optional field | Enter | Leaves field empty/unchanged |
| Exit application | 6 (from menu) | Terminates the program |

---

## Tips

1. **Task IDs**: Remember the task ID when adding tasks - you'll need it for update, delete, and status toggle operations.

2. **Optional Description**: You can skip the task description by pressing Enter when prompted.

3. **Partial Updates**: When updating a task, you can keep the current title or description by pressing Enter without typing anything.

4. **Keep Adding**: After any operation (except Exit), the menu redisplays, so you can immediately add another task.

5. **Session Data**: All task data is lost when you exit the application. This is expected behavior for Phase I (in-memory only).

---

## Testing Checklist

Use this checklist to verify the application works correctly:

### Basic Features
- [ ] Welcome message displays on startup
- [ ] Menu options 1-6 are displayed
- [ ] Can add a task with title and description
- [ ] Empty task title is rejected with error message
- [ ] Can view task list showing ID, title, and status
- [ ] "No tasks available." displays when list is empty
- [ ] Can update task title and/or description
- [ ] Invalid task ID shows error message
- [ ] Can delete a task
- [ ] Deleted task no longer appears in list
- [ ] Can toggle task between Complete and Incomplete
- [ ] Status changes display correctly in task list
- [ ] Application exits cleanly when selecting option 6

### Error Handling
- [ ] Non-numeric menu selection shows error and redisplays menu
- [ ] Menu selection outside 1-6 range shows error and redisplays menu
- [ ] Non-numeric task ID shows error message
- [ ] Empty task title during update shows error message

### Performance
- [ ] Adding a task takes under 15 seconds
- [ ] Viewing 50 tasks takes under 1 second
- [ ] Any operation completes in under 10 seconds

### User Experience
- [ ] Error messages are clear and user-friendly
- [ ] Application never crashes (handles all errors gracefully)
- [ ] Menu redisplays after every action except Exit

---

## Troubleshooting

### "python: command not found"

**Solution**: Install Python from [python.org](https://www.python.org/downloads/) or use `python3` instead of `python`.

### Application won't start

**Solution**: Ensure you're in the correct directory and `todo_app.py` exists:
```bash
ls todo_app.py  # Should show the file
```

### Tasks disappear after closing application

**Solution**: This is expected behavior for Phase I. The application stores all data in memory only. All tasks are lost when the program exits.

---

## Getting Help

If you encounter issues:

1. Check that you're using Python 3.11 or higher: `python --version`
2. Ensure you're running from the correct directory
3. Verify `todo_app.py` file exists and is not corrupted
4. Review error messages for clues about what went wrong

---

## Next Steps

After verifying the application works:

1. Try the 5 core operations: Add, View, Update, Delete, Toggle Status
2. Test error scenarios: Invalid inputs, empty titles, non-existent task IDs
3. Verify performance requirements meet the success criteria
4. Report any issues or deviations from the specification

---

## Phase I Limitations

This is Phase I of the Evolution of Todo project. The following features are **not available** in this phase:

- Persistent data storage (tasks are lost on exit)
- Multiple user support
- Task search or filtering
- Task categories, tags, or priorities
- Task due dates or reminders
- Export or import features
- Web or API interface

These features may be considered in future phases (II-V) as the project evolves.
