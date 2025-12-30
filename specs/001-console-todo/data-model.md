# Data Model: Phase I - Console Todo Application

**Feature**: [001-console-todo](spec.md)
**Date**: 2025-12-30

## Overview

This document describes the data model for the Phase I console Todo application. The application stores tasks in memory only, with no persistence to files or databases.

---

## Entity: Task

### Description

A Task represents a single todo item that a user can create, view, update, delete, and toggle between complete/incomplete status.

### Attributes

| Attribute | Type | Required | Default | Constraints | Validation Rules |
|-----------|---------|-----------|----------|------------------|
| id | Integer | Yes | Auto-generated | Must be unique, auto-incremented starting from 1 | No manual assignment, no reuse after deletion |
| title | String | Yes | None | Cannot be empty or whitespace only | Must pass `strip()` check and `if not title:` validation |
| description | String | No | Empty string ("") | No constraints | Optional field, can be empty |
| completion_status | Boolean | No | False (Incomplete) | Must be either `True` (Complete) or `False` (Incomplete) | Toggle between two states |

### Python Representation

```python
task = {
    "id": 1,  # Integer, auto-incremented
    "title": "Buy groceries",  # String, required, non-empty
    "description": "Milk, eggs, bread",  # String, optional
    "completion_status": False  # Boolean, False = Incomplete, True = Complete
}
```

---

## Data Storage

### In-Memory List

**Structure**: Python list containing task dictionaries

```python
tasks = [
    {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "completion_status": False
    },
    {
        "id": 2,
        "title": "Clean house",
        "description": "",
        "completion_status": True
    }
]
```

**Properties**:
- Ordered collection maintains creation order
- O(1) append for adding new tasks
- O(n) iteration for viewing/searching
- O(n) deletion by list comprehension/filter
- Data exists only during program execution
- No persistence across application restarts

### Task ID Counter

**Implementation**: Simple integer tracking next ID to assign

```python
next_task_id = 1  # Starts at 1, increments after each task creation

# When adding a task:
new_task_id = next_task_id
next_task_id += 1
```

**Properties**:
- Guaranteed unique IDs during runtime
- IDs never reused after deletion (per spec requirement)
- Incremented by 1 for each new task

---

## State Transitions

### Task Completion Status

```
Incomplete (False)  <---->  Complete (True)
        |                               |
        | User triggers toggle status     | User triggers toggle status
        |                               |
        V                               V
    Status changes to Complete       Status changes to Incomplete
```

**Operation**: `toggle_task_status(task_id)` - finds task by ID and flips `completion_status` boolean

### Task Lifecycle

```
         +-----------------+
         |  Task Created  |  <-- title + optional description provided
         | (Incomplete)   |  <-- ID auto-generated
         +-----------------+
                |
                | Update Task
                | (title and/or description)
                V
         +-----------------+
         |  Task Updated  |  <-- title/description changed
         +-----------------+

         +-----------------+
         |  Task Toggled  |  <-- Completion status changed
         +-----------------+

         +-----------------+
         |  Task Deleted   |  <-- Removed from in-memory list
         +-----------------+
```

---

## Validation Rules

### On Task Creation

1. **Title Validation**
   - Input: `user_title = input().strip()`
   - Check: `if not user_title:` → Reject with error message
   - Pass: `if user_title:` → Accept and create task

2. **ID Assignment**
   - Auto-generate: `new_id = next_task_id`
   - Increment counter: `next_task_id += 1`
   - No user input allowed for ID

### On Task Update

1. **ID Validation**
   - User provides `task_id` as integer
   - Check: task with that ID exists in `tasks` list
   - Fail: Display error, return to menu

2. **Field Validation**
   - New title: Cannot be empty/whitespace (same rule as creation)
   - Description: Optional, can be empty or any string

### On Task Deletion

1. **ID Validation**
   - User provides `task_id` as integer
   - Check: task with that ID exists in `tasks` list
   - Fail: Display error, return to menu

2. **Deletion**
   - Remove task from `tasks` list
   - ID is NOT reused (counter continues incrementing)

### On Status Toggle

1. **ID Validation**
   - User provides `task_id` as integer
   - Check: task with that ID exists in `tasks` list
   - Fail: Display error, return to menu

2. **Toggle**
   - Find task by ID
   - `task["completion_status"] = not task["completion_status"]`

---

## Data Integrity Rules

1. **Uniqueness**: Each task ID is unique within a single runtime session
2. **Order Preservation**: Tasks maintain insertion order in the list
3. **Required Fields**: Title must always be non-empty/whitespace
4. **Default Values**: Completion status defaults to False (Incomplete), description defaults to ""
5. **No Null Values**: All fields are initialized; no `None` values in task dictionaries

---

## Relationships

**No Relationships**: Task entity has no relationships to other entities. Phase I is limited to a single user, single session, independent task management. No tasks, users, categories, or dependencies.

---

## Phase I Constraints Compliance

- ✅ In-memory storage only (no files, no databases)
- ✅ Single entity (Task) with simple structure
- ✅ No relationships or foreign keys
- ✅ No schema evolution requirements (single session only)
- ✅ No data persistence across restarts
- ✅ No migration or rollback concerns
- ✅ No complex data types (only basic Python types)
