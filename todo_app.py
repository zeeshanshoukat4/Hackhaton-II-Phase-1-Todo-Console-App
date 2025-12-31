"""
Phase I - Console Todo Application

A simple console-based Todo application for a single user, using in-memory storage.
This is Phase I of Evolution of Todo project.

Features:
- Add tasks with title and optional description
- View all tasks with ID, title, and status
- Update task details (title and/or description)
- Delete tasks
- Toggle task completion status (Complete/Incomplete)

Constraints:
- In-memory storage only (no persistence)
- Single user
- No database, files, or external services
- Menu-driven CLI interface
"""

# Phase 1: Setup (Shared Infrastructure)
# T001: Create Python file with main structure placeholder
# T002: Define global variables for task storage

tasks = []  # In-memory list of task dictionaries
next_task_id = 1  # Auto-incrementing counter for task IDs


# Phase 2: Foundational (Blocking Prerequisites)
# These functions form the core infrastructure that MUST be complete before any user story can be implemented


# T003: Implement display_welcome() function to show welcome message (FR-001)
def display_welcome():
    """Display welcome message when application starts."""
    print("=" * 50)
    print("       WELCOME TO TODO APP")
    print("       Manage your tasks simply")
    print("=" * 50)
    print()


# T004: Implement display_menu() function to show 6 menu options (FR-013)
def display_menu():
    """Display main menu options to user."""
    print("\n" + "=" * 50)
    print("             TODO APP MENU")
    print("=" * 50)
    print("  [1]  Add Task        - Create new task")
    print("  [2]  View Tasks      - See all your tasks")
    print("  [3]  Update Task     - Edit task details")
    print("  [4]  Delete Task     - Remove a task")
    print("  [5]  Toggle Status   - Mark Complete/Incomplete")
    print("  [6]  Exit            - Close application")
    print("=" * 50)


# T005: Implement get_user_input(prompt: str) helper function
def get_user_input(prompt: str) -> str:
    """
    Get user input from console with a prompt message.

    Args:
        prompt: String to display before waiting for input

    Returns:
        User's input as string with leading/trailing whitespace stripped
    """
    return input(prompt).strip()


# T006: Implement get_menu_choice() function with validation for numbers 1-6 (FR-012)
def get_menu_choice() -> int:
    """
    Get and validate user's menu selection (1-6).

    Returns:
        Integer between 1 and 6 (inclusive)

    Handles:
        - Invalid input (non-numeric)
        - Out of range (not 1-6)
    """
    while True:
        try:
            choice = int(get_user_input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Error: Invalid selection. Please enter a number between 1 and 6.")
                print()
        except ValueError:
            print("Error: Invalid selection. Please enter a number between 1 and 6.")
            print()


# T007: Implement display_error(message: str) helper function
def display_error(message: str):
    """
    Display a formatted error message to user.

    Args:
        message: Error message string
    """
    print(f"Error: {message}")


# Phase 3: User Story 1 - Add and View Tasks (Priority: P1) MVP
# Goal: Enable users to create tasks and view task list


# T009: Implement add_task() function (FR-002, FR-003, FR-004, FR-010)
def add_task(tasks_list: list, next_id: int) -> tuple[list, int]:
    """
    Create a new task and add it to the in-memory task list.

    Args:
        tasks_list: List of existing task dictionaries
        next_id: Current counter for next task ID

    Returns:
        Tuple (updated_tasks, new_next_id)
        - updated_tasks: List with new task appended
        - new_next_id: Incremented ID counter

    User Interaction:
        1. Prompts for task title
        2. Validates title (reject if empty/whitespace)
        3. Prompts for optional description
        4. Creates task with auto-incremented ID and Incomplete status
        5. Displays success message

    Error Handling:
        - Empty/whitespace title: Error message, return without creating task
    """
    # Prompt for task title
    title = get_user_input("Enter task title: ")

    # Validate title - reject if empty or whitespace only (FR-003)
    if not title:
        display_error("Title cannot be empty. Please try again.")
        return tasks_list, next_id

    # Prompt for optional description (FR-002)
    description = get_user_input("Enter task description (optional, press Enter to skip): ")

    # Create task dictionary with auto-incremented ID and Incomplete status (FR-004, FR-010)
    new_task = {
        "id": next_id,
        "title": title,
        "description": description,
        "completion_status": False  # Incomplete by default
    }

    # Add task to list and increment ID counter
    tasks_list.append(new_task)
    new_next_id = next_id + 1

    # Display success message
    print("\n" + "+" + "-" * 48 + "+")
    print("|       [OK] TASK ADDED SUCCESS [OK]       |")
    print("+" + "-" * 48 + "+")
    print()
    print(f"  # Task ID: {new_task['id']}")
    print(f"  * Title: {new_task['title']}")
    if new_task['description']:
        print(f"  - Desc: {new_task['description']}")
    print()
    return tasks_list, new_next_id


# T011: Implement view_tasks() function (FR-005, FR-006)
def view_tasks(tasks_list: list):
    """
    Display all tasks with ID, title, and completion status.

    Args:
        tasks_list: List of task dictionaries

    Output:
        - If tasks exist: Displays formatted list with ID, title, and status
        - If no tasks: Displays "No tasks available."
    """
    # Check if task list is empty (FR-006)
    if not tasks_list:
        print("\n" + "+" + "-" * 48 + "+")
        print("|       [EMPTY] NO TASKS YET [EMPTY]      |")
        print("+" + "-" * 48 + "+")
        print("   Add a task to get started!")
        print()
        return

    # Display all tasks with ID, title, status, and description (FR-005)
    print("\n" + "+" + "-" * 48 + "+")
    print("|         YOUR TASKS (" + f"{len(tasks_list)} total)".center(20) + "        |")
    print("+" + "-" * 48 + "+")
    print()
    for task in tasks_list:
        status = "[OK] COMPLETE" if task["completion_status"] else "[ ] INCOMPLETE"
        print(f"  +{'-' * 46}+")
        print(f"  |  ID: {task['id']:<41}|")
        print(f"  |  Title: {task['title']:<39}|")
        if task["description"]:
            desc = task["description"][:42] if len(task["description"]) > 42 else task["description"]
            print(f"  |  Desc: {desc:<41}|")
        print(f"  |  Status: {status:<38}|")
        print(f"  +{'-' * 46}+")
        print()
    print()


# Phase 4: User Story 2 - Update Task Details (Priority: P2)
# Goal: Enable users to modify task title and/or description


# T013: Implement update_task() function with ID validation and field updates (FR-007, FR-011)
def update_task(tasks_list: list) -> list:
    """
    Update the title and/or description of an existing task.

    Args:
        tasks_list: List of task dictionaries

    Returns:
        updated_tasks list with modified task

    User Interaction:
        1. Prompts for task ID
        2. Validates task exists (displays current details)
        3. Prompts for new title (or press Enter to keep current)
        4. Prompts for new description (or press Enter to keep current)
        5. Updates task with provided values
        6. Displays success message

    Error Handling:
        - Invalid task ID: Error message, return without updating
        - Empty/whitespace title when providing new value: Error message, return without updating
    """
    # Prompt for task ID
    task_id_input = get_user_input("Enter task ID to update: ")

    # Validate task ID is numeric
    try:
        task_id = int(task_id_input)
    except ValueError:
        display_error(f"Task with ID {task_id_input} not found. Please try again.")
        print()
        return tasks_list

    # Find task by ID (FR-011)
    task = None
    for t in tasks_list:
        if t["id"] == task_id:
            task = t
            break

    # If task not found, display error
    if task is None:
        display_error(f"Task with ID {task_id} not found. Please try again.")
        print()
        return tasks_list

    # Display current task details
    status = "Complete" if task["completion_status"] else "Incomplete"
    print("\n" + "+" + "-" * 48 + "+")
    print("|       CURRENT TASK DETAILS               |")
    print("+" + "-" * 48 + "+")
    print()
    print(f"  +{'-' * 46}+")
    print(f"  |  Task ID    : {task['id']:<37}|")
    print(f"  |  Title      : {task['title']:<37}|")
    print(f"  |  Description: {task['description'] if task['description'] else '(none)':<37}|")
    print(f"  |  Status     : {status:<37}|")
    print(f"  +{'-' * 46}+")
    print()

    # Prompt for new title (optional - press Enter to keep current)
    new_title = get_user_input("Enter new title (or press Enter to keep current): ")

    # If user provides new title, validate it
    if new_title:
        if not new_title.strip():
            display_error("Title cannot be empty. Please try again.")
            print()
            return tasks_list
        task["title"] = new_title.strip()

    # Prompt for new description (optional - press Enter to keep current)
    new_description = get_user_input("Enter new description (or press Enter to keep current): ")
    if new_description:
        task["description"] = new_description

    # Display success message
    print("\n" + "+" + "-" * 48 + "+")
    print("|       [UPDATED] TASK SAVED [UPDATED]     |")
    print("+" + "-" * 48 + "+")
    print()

    return tasks_list


# Phase 5: User Story 3 - Delete Tasks (Priority: P3)
# Goal: Enable users to remove tasks from the list


# T015: Implement delete_task() function with confirmation prompt and ID validation (FR-008, FR-011)
def delete_task(tasks_list: list) -> list:
    """
    Delete a task from the task list by ID.

    Args:
        tasks_list: List of task dictionaries

    Returns:
        updated_tasks list with task removed

    User Interaction:
        1. Prompts for task ID
        2. Confirms deletion
        3. If confirmed: Deletes task
        4. Displays success message

    Error Handling:
        - Invalid task ID: Error message, return without deleting
        - Deletion cancelled: Return without deleting
    """
    # Prompt for task ID
    task_id_input = get_user_input("Enter task ID to delete: ")

    # Validate task ID is numeric
    try:
        task_id = int(task_id_input)
    except ValueError:
        display_error(f"Task with ID {task_id_input} not found. Please try again.")
        print()
        return tasks_list

    # Find task by ID (FR-011)
    task = None
    for t in tasks_list:
        if t["id"] == task_id:
            task = t
            break

    # If task not found, display error
    if task is None:
        display_error(f"Task with ID {task_id} not found. Please try again.")
        print()
        return tasks_list

    # Display task details for confirmation
    status = "Complete" if task["completion_status"] else "Incomplete"
    print("\n" + "+" + "-" * 48 + "+")
    print("|       [!!] TASK TO DELETE [!!]           |")
    print("+" + "-" * 48 + "+")
    print()
    print(f"  +{'-' * 46}+")
    print(f"  |  Task ID    : {task['id']:<37}|")
    print(f"  |  Title      : {task['title']:<37}|")
    print(f"  |  Description: {task['description'] if task['description'] else '(none)':<37}|")
    print(f"  |  Status     : {status:<37}|")
    print(f"  +{'-' * 46}+")
    print()

    # Confirm deletion
    confirmation = get_user_input("Are you sure you want to delete this task? (y/n): ").lower()

    if confirmation == "y":
        # Remove task from list
        tasks_list.remove(task)
        print("\n" + "+" + "-" * 48 + "+")
        print("|       [DELETED] TASK REMOVED [DELETED]   |")
        print("+" + "-" * 48 + "+")
    else:
        print("\n" + "+" + "-" * 48 + "+")
        print("|       [CANCELLED] TASK IS SAFE           |")
        print("+" + "-" * 48 + "+")

    print()
    return tasks_list


# Phase 6: User Story 4 - Mark Task Complete/Incomplete (Priority: P4)
# Goal: Enable users to toggle task completion status


# T017: Implement toggle_task_status() function with ID validation and status toggle (FR-009, FR-011)
def toggle_task_status(tasks_list: list) -> list:
    """
    Toggle a task's completion status between Complete and Incomplete.

    Args:
        tasks_list: List of task dictionaries

    Returns:
        updated_tasks list with task status toggled

    User Interaction:
        1. Prompts for task ID
        2. Toggles status (Incomplete -> Complete or Complete -> Incomplete)
        3. Displays success message

    Error Handling:
        - Invalid task ID: Error message, return without toggling
    """
    # Prompt for task ID
    task_id_input = get_user_input("Enter task ID to toggle status: ")

    # Validate task ID is numeric
    try:
        task_id = int(task_id_input)
    except ValueError:
        display_error(f"Task with ID {task_id_input} not found. Please try again.")
        print()
        return tasks_list

    # Find task by ID (FR-011)
    task = None
    for t in tasks_list:
        if t["id"] == task_id:
            task = t
            break

    # If task not found, display error
    if task is None:
        display_error(f"Task with ID {task_id} not found. Please try again.")
        print()
        return tasks_list

    # Toggle completion status (FR-009)
    task["completion_status"] = not task["completion_status"]

    # Display success message with new status
    new_status = "[OK] COMPLETE" if task["completion_status"] else "[ ] INCOMPLETE"
    print("\n" + "+" + "-" * 48 + "+")
    print("|       [CHANGED] STATUS UPDATED [CHANGED] |")
    print("+" + "-" * 48 + "+")
    print()
    print(f"  +{'-' * 46}+")
    print(f"  |  Task ID    : {task['id']:<37}|")
    print(f"  |  Title      : {task['title']:<37}|")
    print(f"  |  New Status : {new_status:<37}|")
    print(f"  +{'-' * 46}+")
    print()

    return tasks_list


# Phase 7: User Story 5 - Exit Application (Priority: P5)
# Goal: Enable users to cleanly exit the application
# T019: Integrate exit logic into main menu (choice 6) with break statement (FR-015)
# This is already implemented in the main() function below


# Main application loop (with all user story integrations)
def main():
    """Main application loop controlling CLI flow."""
    global tasks, next_task_id

    # Display welcome message once (FR-001)
    display_welcome()

    # Main menu loop (FR-013, FR-015)
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == 1:
            # T010: Integrate add_task() into main menu (choice 1) with success/error handling (FR-011)
            tasks, next_task_id = add_task(tasks, next_task_id)

        elif choice == 2:
            # T012: Integrate view_tasks() into main menu (choice 2) (FR-013)
            view_tasks(tasks)

        elif choice == 3:
            # T014: Integrate update_task() into main menu (choice 3) (FR-013)
            tasks = update_task(tasks)

        elif choice == 4:
            # T016: Integrate delete_task() into main menu (choice 4) (FR-013)
            tasks = delete_task(tasks)

        elif choice == 5:
            # T018: Integrate toggle_task_status() into main menu (choice 5) (FR-013)
            tasks = toggle_task_status(tasks)

        elif choice == 6:
            # T019: Integrate exit logic into main menu (choice 6) with break statement (FR-015)
            break


# Phase 8: Polish & Cross-Cutting Concerns
# T020-T023: Final validation tasks (manual testing per quickstart.md checklist)
# Note: Testing will be done manually by running the application


# Main guard for script execution
if __name__ == "__main__":
    main()
