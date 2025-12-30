# Research: Phase I - Console Todo Application

**Feature**: [001-console-todo](spec.md)
**Date**: 2025-12-30
**Purpose**: Document technical decisions for implementation

## Decision Summary

All technical choices are documented below with rationales and alternatives considered. No needs for clarification remain.

---

## Python Version Selection

**Decision**: Python 3.11+

**Rationale**:
- Python 3.11+ offers improved error messages and performance
- Widely available across platforms (Windows, Linux, macOS)
- Supports modern typing syntax for better code clarity
- Standard library provides all needed functionality for console I/O

**Alternatives Considered**:
- Python 3.8+: Rejected - older versions have less helpful error messages
- Python 3.12+: Rejected - Python 3.11 provides a stable, widely-supported baseline

---

## Dependencies Strategy

**Decision**: Python standard library only (no external packages)

**Rationale**:
- Phase I constraints specify "No external modules or services"
- Standard library provides all needed components: `input()`, `print()`, lists, dictionaries
- Zero installation complexity for users
- Aligns with "keep it simple" principle for MVP

**Alternatives Considered**:
- Using `rich` or `prompt_toolkit` for CLI: Rejected - violates Phase I "no external modules" constraint
- Using `click` for CLI framework: Rejected - adds unnecessary complexity for simple menu

---

## Data Storage Approach

**Decision**: In-memory Python list of dictionaries

**Rationale**:
- Spec requires "in-memory storage only" with "no database" and "no files"
- Python list provides O(1) append, O(n) iteration (sufficient for single-user console app)
- Dictionary per task provides named fields: ID, title, description, completion status
- Simple and idiomatic Python pattern

**Alternatives Considered**:
- Using `dataclasses` or `pydantic` models: Rejected - requires external import, dictionaries are sufficient
- Using object-oriented classes: Rejected - adds unnecessary abstraction for Phase I simplicity
- Using `namedtuple`: Rejected - dictionaries allow easier field updates

---

## Task ID Generation

**Decision**: Numeric counter starting at 1, incrementing by 1, no reuse

**Rationale**:
- Spec requires "auto-incremented", "unique during runtime"
- Simple integer counter: `next_id = len(tasks) + 1`
- Deleted IDs not reused prevents confusion (consistent with spec requirement)
- Clear, human-readable IDs

**Alternatives Considered**:
- UUIDs: Rejected - overkill for single-user console app, less readable
- Random numbers: Rejected - adds complexity, no benefit
- Sequential with reuse: Rejected - violates "deleted IDs are not reused" from spec

---

## Input Validation Strategy

**Decision**: Try/except for numeric conversion, string strip/empty check

**Rationale**:
- Handles non-numeric input gracefully without crashing
- `input().strip()` removes whitespace
- Empty string check `if not title:` catches blank entries
- Standard Python error handling approach

**Alternatives Considered**:
- Regular expressions: Rejected - overkill for simple numeric/string validation
- Type hints without runtime checking: Rejected - provides no runtime safety
- External validation libraries: Rejected - violates "no external modules" constraint

---

## CLI Menu Flow Pattern

**Decision**: While True loop with conditional break on exit

**Rationale**:
- Simple, idiomatic Python pattern for interactive applications
- Menu redisplays after each action (per spec requirement)
- Exit option breaks the loop cleanly
- Clear control flow that's easy to understand and maintain

**Alternatives Considered**:
- Recursive function calls: Rejected - risk of stack overflow, less readable
- Event-driven architecture: Rejected - overkill for simple console app
- State machine pattern: Rejected - adds unnecessary complexity

---

## Error Handling Approach

**Decision**: Clear error messages with immediate menu return

**Rationale**:
- Spec requires "clear, user-friendly, and non-crashing" errors
- Try/except catches exceptions before they crash the program
- Error messages guide users (e.g., "Invalid task ID. Please try again.")
- Immediate return to menu allows users to retry

**Alternatives Considered**:
- Logging errors to file: Rejected - violates "no files" constraint
- Exiting on error: Rejected - not user-friendly
- Silent failures: Rejected - violates "clear error messages" requirement

---

## Function Organization

**Decision**: Logical separation with 4 function categories

**Rationale**:
- Spec requires "clear separation of responsibilities"
- Categories: task logic, CLI display/input, data storage, main loop
- Each function has single responsibility (SRP principle from Clean Architecture)
- Easy to test and maintain

**Alternatives Considered**:
- Monolithic single function: Rejected - violates separation of concerns
- Full OOP with classes: Rejected - adds unnecessary complexity for Phase I
- Multiple files/modules: Rejected - Phase I specifies "single Python program"

---

## Edge Case Handling

**Decision**: Explicit checks for identified edge cases

**Rationale**:
- Spec identifies 4 edge cases that need handling
- Explicit if/else checks provide predictable behavior
- User gets clear feedback when edge cases occur

**Edge Cases Covered**:
1. Non-numeric input when number expected → Validate with try/except
2. Extremely long task titles/descriptions → No limit enforced (within memory bounds)
3. Maximum integer value for task IDs → Not a practical concern for console sessions
4. Empty input for task ID operations → Validate before processing

**Alternatives Considered**:
- Silent truncation of long text: Rejected - user loses data without awareness
- Arbitrary length limits: Rejected - not specified, not needed for Phase I
- Ignore edge cases: Rejected - violates "handle gracefully" requirement

---

## Performance Considerations

**Decision**: No optimization beyond Python standard library

**Rationale**:
- Spec success criteria: < 15s to add task, < 1s to view 50 tasks
- Python list operations easily meet these targets
- No premature optimization for simple console app

**Performance Targets**:
- Add task: < 15 seconds → O(1) append operation easily meets this
- View 50 tasks: < 1 second → O(n) iteration easily meets this
- Any operation: < 10 seconds → All operations meet this

**Alternatives Considered**:
- Caching: Rejected - in-memory list already provides O(1) access
- Indexing: Rejected - unnecessary for small data sets in console app
- Lazy loading: Rejected - all data is in memory already

---

## Platform Compatibility

**Decision**: Standard library ensures cross-platform compatibility

**Rationale**:
- Python standard library is available on Windows, Linux, macOS
- `input()` and `print()` work identically across platforms
- No platform-specific code needed

**Alternatives Considered**:
- Windows-specific code: Rejected - would break on Linux/macOS
- Terminal color codes: Rejected - platform-specific, not required
- OS-specific file paths: Rejected - not needed for in-memory only

---

## Testing Strategy

**Decision**: Manual console testing (no automated framework)

**Rationale**:
- Phase I constraints: no external modules/services
- Manual testing sufficient for 5 user stories with 20+ acceptance scenarios
- Each user story independently testable (as designed in spec)

**Testing Coverage**:
- All 5 user stories
- All 15 functional requirements
- All 4 edge cases
- Success criteria verification (timing, error messages)

**Alternatives Considered**:
- pytest: Rejected - external package not allowed in Phase I
- unittest: Rejected - adds complexity, manual testing simpler for console app
- Integration tests: Rejected - overkill for single-file application

---

## Summary of Key Decisions

| Decision | Rationale | Alternative Rejected |
|-----------|------------|-------------------|
| Python 3.11+ | Widely available, modern features | Older versions (less helpful errors) |
| Standard library only | Phase I "no external modules" constraint | Rich, click, prompt_toolkit |
| List of dictionaries | In-memory requirement, simple, idiomatic | Dataclasses, OOP classes |
| Numeric ID counter | Auto-increment, unique, no reuse | UUID, random numbers |
| While True menu loop | Simple, idiomatic, redisplays menu | Recursive calls, state machine |
| Try/except validation | Non-crashing, clear messages | Regex, type hints |
| Function separation | Clear responsibilities, maintainable | Monolithic, full OOP |
| Manual testing | No external dependencies needed | pytest, unittest |

---

## Phase I Compliance Verification

- ✅ No database
- ✅ No files
- ✅ No web/API
- ✅ No authentication
- ✅ No advanced features
- ✅ No future-phase references
- ✅ In-memory storage only
- ✅ Single user
- ✅ Console-based
- ✅ All spec requirements addressed
- ✅ Constitution principles followed
