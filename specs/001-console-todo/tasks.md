---

description: "Task list for Phase I console Todo application implementation"
---

# Tasks: Phase I - Console Todo Application

**Input**: Design documents from `/specs/001-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/cli-interfaces.md, quickstart.md

**Tests**: Tests are NOT included for this feature (Phase I console app relies on manual testing as specified in quickstart.md)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo_app.py` at repository root (main application file)
- All tasks will modify the same file (todo_app.py) - parallel tasks are not possible for this single-file project

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create Python file `todo_app.py` with main structure placeholder (imports, main guard)
- [X] T002 Define global variables for task storage (`tasks = []`, `next_task_id = 1`)

**Checkpoint**: File structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [X] T003 [P] Implement `display_welcome()` function to show welcome message (FR-001)
- [X] T004 [P] Implement `display_menu()` function to show 6 menu options (FR-013)
- [X] T005 [P] Implement `get_user_input(prompt: str)` helper function
- [X] T006 Implement `get_menu_choice()` function with validation for numbers 1-6 (FR-012)
- [X] T007 [P] Implement `display_error(message: str)` helper function
- [X] T008 Create `main()` function with while True loop calling menu and choice functions (FR-013, FR-015)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create tasks and view task list

**Independent Test**: Launch application, add one or more tasks, view task list to confirm all tasks appear with correct ID, title, and status. Verify empty list shows "No tasks available."

### Implementation for User Story 1

- [X] T009 [US1] Implement `add_task(tasks: list, next_id: int) -> tuple[list, int]` function (FR-002, FR-003, FR-004, FR-010)
- [X] T010 [US1] Integrate `add_task()` into main menu (choice 1) with success/error handling (FR-011)
- [X] T011 [US1] Implement `view_tasks(tasks: list)` function (FR-005, FR-006)
- [X] T012 [US1] Integrate `view_tasks()` into main menu (choice 2) (FR-013)

**Checkpoint**: At this point, User Story 1 (Add and View Tasks) should be fully functional and independently testable

---

## Phase 4: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Enable users to modify task title and/or description

**Independent Test**: Create tasks, select update option, provide valid task ID, modify title/description, verify changes persist when viewing task list. Verify invalid ID shows error.

### Implementation for User Story 2

- [X] T013 [US2] Implement `update_task(tasks: list) -> list` function with ID validation and field updates (FR-007, FR-011)
- [X] T014 [US2] Integrate `update_task()` into main menu (choice 3) (FR-013)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove tasks from the list

**Independent Test**: Create multiple tasks, select delete option, remove one task, confirm task no longer appears while other tasks remain. Verify invalid ID shows error.

### Implementation for User Story 3

- [X] T015 [US3] Implement `delete_task(tasks: list) -> list` function with confirmation prompt and ID validation (FR-008, FR-011)
- [X] T016 [US3] Integrate `delete_task()` into main menu (choice 4) (FR-013)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Mark Task Complete/Incomplete (Priority: P4)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Create tasks, select toggle option, change completion status, verify status updates correctly when viewing task list. Verify invalid ID shows error.

### Implementation for User Story 4

- [X] T017 [US4] Implement `toggle_task_status(tasks: list) -> list` function with ID validation and status toggle (FR-009, FR-011)
- [X] T018 [US4] Integrate `toggle_task_status()` into main menu (choice 5) (FR-013)

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Exit Application (Priority: P5)

**Goal**: Enable users to cleanly exit the application

**Independent Test**: Launch application, select option 6 (Exit), confirm application terminates cleanly without errors.

### Implementation for User Story 5

- [X] T019 [US5] Integrate exit logic into main menu (choice 6) with break statement (FR-015)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and ensure all requirements are met

- [X] T020 Verify all 15 functional requirements are implemented (cross-check against spec.md)
- [X] T021 Test all error scenarios: invalid menu choice, invalid task ID, empty task title (SC-005)
- [X] T022 Verify all success criteria: timing, error messages, graceful handling (SC-001 through SC-005)
- [X] T023 Run quickstart.md checklist to verify all features work as specified

**Checkpoint**: Phase I implementation complete and ready for validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories proceed sequentially in priority order (P1 → P2 → P3 → P4 → P5)
  - Stories can work independently once Foundational phase is complete
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Depends on Foundational (Phase 2) - Can integrate with US1 but independently testable
- **User Story 3 (P3)**: Depends on Foundational (Phase 2) - Can integrate with US1/US2 but independently testable
- **User Story 4 (P4)**: Depends on Foundational (Phase 2) - Can integrate with US1/US2/US3 but independently testable
- **User Story 5 (P5)**: Depends on Foundational (Phase 2) - Standalone exit functionality

### Within Each User Story

- Integration tasks must follow implementation tasks
- Complete story before moving to next priority
- All tasks in single file (todo_app.py) - no parallel execution possible

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T002)
2. Complete Phase 2: Foundational (T003-T008) - CRITICAL - blocks all stories
3. Complete Phase 3: User Story 1 (T009-T012)
4. **STOP and VALIDATE**: Test User Story 1 independently per quickstart.md checklist
5. Demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T008)
2. Add User Story 1 → Test independently → Demo (MVP!) (T009-T012)
3. Add User Story 2 → Test independently → Demo (T013-T014)
4. Add User Story 3 → Test independently → Demo (T015-T016)
5. Add User Story 4 → Test independently → Demo (T017-T018)
6. Add User Story 5 → Test independently → Demo (T019)
7. Run Polish phase → Final validation (T020-T023)
8. Each story adds value without breaking previous stories

---

## Notes

- All tasks modify `todo_app.py` - single-file architecture for Phase I
- No parallel tasks possible (all modify same file)
- Each user story independently testable per spec.md requirements
- Use quickstart.md testing checklist after completing each story
- Verify all FR requirements mapped to tasks
- All error handling must be graceful (no crashes) per SC-005

---

## Task Reference Mapping

### User Story 1 - Add and View Tasks (P1)
- T009: Implements FR-002 (task creation), FR-003 (title validation), FR-004 (auto-increment ID), FR-010 (default incomplete)
- T010: Implements FR-011 (error for invalid inputs)
- T011: Implements FR-005 (display tasks), FR-006 (empty list message)
- T012: Implements FR-013 (menu redisplay)

### User Story 2 - Update Task Details (P2)
- T013: Implements FR-007 (update task), FR-011 (invalid task ID error)
- T014: Implements FR-013 (menu redisplay)

### User Story 3 - Delete Tasks (P3)
- T015: Implements FR-008 (delete task), FR-011 (invalid task ID error)
- T016: Implements FR-013 (menu redisplay)

### User Story 4 - Mark Task Complete/Incomplete (P4)
- T017: Implements FR-009 (toggle status), FR-011 (invalid task ID error)
- T018: Implements FR-013 (menu redisplay)

### User Story 5 - Exit Application (P5)
- T019: Implements FR-015 (clean exit)

### Foundational & Setup
- T001-T002: File structure and data storage
- T003: Implements FR-001 (welcome message)
- T004-T007: Helper functions for CLI
- T006: Implements FR-012 (invalid menu option error)
- T008: Implements FR-013 (menu loop)

### Polish
- T020-T023: Verify all success criteria (SC-001 through SC-005) and requirements
