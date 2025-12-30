# CLI Interfaces: Phase I - Console Todo Application

**Feature**: [001-console-todo](spec.md)
**Date**: 2025-12-30

## Overview

This document defines the contract for each CLI interface (function) in the console Todo application. These contracts specify inputs, outputs, and error conditions for each user-facing operation.

---

## Function: `display_welcome()`

**Purpose**: Display the welcome message when application starts

**Input**: None

**Output**:
- Displays to console: `Welcome to your Todo App – manage your tasks simply and efficiently.`

**Error Conditions**: None

**Specification Reference**: FR-001

---

## Function: `display_menu()`

**Purpose**: Display the main menu options to the user

**Input**: None

**Output**:
- Displays to console:
  ```
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete / Incomplete
  6. Exit
  ```

**Error Conditions**: None

**Specification Reference**: FR-013 (menu redisplay)

---

## Function: `get_user_input(prompt: str) -> str`

**Purpose**: Get user input from console with a prompt message

**Input**:
- `prompt`: String to display before waiting for input

**Output**:
- Returns: User's input as string (including whitespace)
- Strips leading/trailing whitespace

**Error Conditions**: None (returns whatever user types, including empty string)

**Example**:
```python
title = get_user_input("Enter task title: ")
# User types: "  Buy groceries  "
# Returns: "Buy groceries"
```

---

## Function: `get_menu_choice() -> int`

**Purpose**: Get and validate user's menu selection (1-6)

**Input**: None (displays menu internally)

**Output**:
- Returns: Integer between 1 and 6 (inclusive)

**Error Conditions**:
- Invalid input (non-numeric, out of range 1-6):
  - Displays error: `Invalid selection. Please enter a number between 1 and 6.`
  - Redisplays menu
  - Reprompts for input

**Specification Reference**: FR-012, SC-004, SC-005

---

## Function: `add_task(tasks: list, next_id: int) -> tuple[list, int]`

**Purpose**: Create a new task and add it to the in-memory task list

**Input**:
- `tasks`: List of existing task dictionaries
- `next_id`: Current counter for next task ID

**Output**:
- Returns: Tuple `(updated_tasks, new_next_id)`
  - `updated_tasks`: List with new task appended
  - `new_next_id`: Incremented ID counter (`next_id + 1`)

**User Interaction**:
1. Prompts: `Enter task title: `
2. Validates title (reject if empty/whitespace)
3. Prompts: `Enter task description (optional, press Enter to skip): `
4. Creates task with auto-incremented ID and Incomplete status
5. Displays success: `Task added successfully.`

**Error Conditions**:
- Empty/whitespace title:
  - Displays error: `Title cannot be empty. Please try again.`
  - Returns to menu without creating task

**Specification Reference**: FR-002, FR-003, FR-004, FR-010

---

## Function: `view_tasks(tasks: list) -> None`

**Purpose**: Display all tasks with ID, title, and completion status

**Input**:
- `tasks`: List of task dictionaries

**Output**:
- If tasks exist: Displays formatted list
  ```
  Task List:
  [1] [Complete] Buy groceries
  [2] [Incomplete] Clean house
  ```
- If no tasks: Displays: `No tasks available.`

**Error Conditions**: None

**Specification Reference**: FR-005, FR-006

---

## Function: `update_task(tasks: list) -> list`

**Purpose**: Update the title and/or description of an existing task

**Input**:
- `tasks`: List of task dictionaries

**Output**:
- Returns: `updated_tasks` list with modified task

**User Interaction**:
1. Prompts: `Enter task ID to update: `
2. Validates task exists (displays current details)
3. Prompts: `Enter new title (or press Enter to keep current): `
4. Prompts: `Enter new description (or press Enter to keep current): `
5. Updates task with provided values
6. Displays success: `Task updated successfully.`

**Error Conditions**:
- Invalid task ID:
  - Displays error: `Task with ID X not found. Please try again.`
  - Returns to menu without updating

- Empty/whitespace title when providing new title:
  - Displays error: `Title cannot be empty. Please try again.`
  - Returns to menu without updating

**Specification Reference**: FR-007, FR-011

---

## Function: `delete_task(tasks: list) -> list`

**Purpose**: Delete a task from the task list by ID

**Input**:
- `tasks`: List of task dictionaries

**Output**:
- Returns: `updated_tasks` list with task removed

**User Interaction**:
1. Prompts: `Enter task ID to delete: `
2. Confirms: `Are you sure you want to delete this task? (y/n): `
3. If confirmed: Deletes task
4. Displays success: `Task deleted successfully.`

**Error Conditions**:
- Invalid task ID:
  - Displays error: `Task with ID X not found. Please try again.`
  - Returns to menu without deleting

- Deletion cancelled:
  - Returns to menu without deleting

**Specification Reference**: FR-008, FR-011

---

## Function: `toggle_task_status(tasks: list) -> list`

**Purpose**: Toggle a task's completion status between Complete and Incomplete

**Input**:
- `tasks`: List of task dictionaries

**Output**:
- Returns: `updated_tasks` list with task status toggled

**User Interaction**:
1. Prompts: `Enter task ID to toggle status: `
2. Toggles status (Incomplete → Complete or Complete → Incomplete)
3. Displays success: `Task marked as [new status].`

**Error Conditions**:
- Invalid task ID:
  - Displays error: `Task with ID X not found. Please try again.`
  - Returns to menu without toggling

**Specification Reference**: FR-009, FR-011

---

## Function: `main() -> None`

**Purpose**: Main application loop controlling CLI flow

**Input**: None

**Output**:
- Runs interactive console application until user selects Exit

**Control Flow**:
1. Call `display_welcome()` (once)
2. Enter `while True:` loop
3. Call `display_menu()`
4. Call `get_menu_choice()`
5. Switch on choice (1-6):
   - 1: Call `add_task()`
   - 2: Call `view_tasks()`
   - 3: Call `update_task()`
   - 4: Call `delete_task()`
   - 5: Call `toggle_task_status()`
   - 6: Break loop (exit application)
6. Loop continues until exit

**Error Conditions**:
- All errors handled in called functions
- Application never crashes (SC-005)
- Returns to menu after any operation except exit (FR-013)

**Specification Reference**: FR-001, FR-013, FR-015, SC-005

---

## Helper Function: `display_error(message: str) -> None`

**Purpose**: Display a formatted error message to the user

**Input**:
- `message`: Error message string

**Output**:
- Displays to console: `Error: {message}` (formatted consistently)

**Error Conditions**: None

**Specification Reference**: SC-004, SC-005

---

## Data Structures

### Task Dictionary

```python
{
    "id": int,              # Unique auto-incremented ID
    "title": str,           # Required, non-empty
    "description": str,      # Optional, can be empty string
    "completion_status": bool # True = Complete, False = Incomplete
}
```

### Task List

```python
tasks: list[dict]  # List of task dictionaries
```

### ID Counter

```python
next_task_id: int  # Starts at 1, increments after each task creation
```

---

## Input Validation Rules

| Context | Input Type | Validation | Error Message |
|---------|-------------|-------------|---------------|
| Menu choice | Integer | Must be 1-6 | `Invalid selection. Please enter a number between 1 and 6.` |
| Task ID (update/delete/toggle) | Integer | Must exist in `tasks` | `Task with ID X not found. Please try again.` |
| Task title (add) | String | Must not be empty/whitespace | `Title cannot be empty. Please try again.` |
| Task title (update) | String | Must not be empty/whitespace if providing new value | `Title cannot be empty. Please try again.` |
| Task description | String | Optional, any value | None |

---

## Error Message Format

All error messages follow consistent pattern:

```
Error: {specific message}
```

**Examples**:
- `Error: Title cannot be empty. Please try again.`
- `Error: Task with ID 5 not found. Please try again.`
- `Error: Invalid selection. Please enter a number between 1 and 6.`

---

## Success Message Format

All success messages follow consistent pattern:

```
{operation} successfully.
```

**Examples**:
- `Task added successfully.`
- `Task updated successfully.`
- `Task deleted successfully.`
- `Task marked as Complete.`

---

## Phase I Constraints Compliance

- ✅ No API endpoints (CLI function interfaces only)
- ✅ No HTTP/REST contracts
- ✅ No request/response schemas
- ✅ Function-level contracts sufficient for console app
- ✅ All inputs validated before processing
- ✅ All errors handled gracefully (no crashes)
- ✅ Clear, user-friendly messages
