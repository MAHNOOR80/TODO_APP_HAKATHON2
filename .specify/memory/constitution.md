<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Rationale: Added feature progression model (Basic, Intermediate, Advanced levels) and expanded scope
- Added sections: Feature Progression Roadmap, Success Criteria by Level, Intermediate and Advanced Feature Requirements
- Modified principles: Extended Task Structure to support priorities, tags, due dates, and recurrence
- Removed sections: N/A
- Templates status:
  ✅ .specify/templates/plan-template.md (validated - Constitution Check section compatible)
  ✅ .specify/templates/spec-template.md (validated - requirements alignment compatible)
  ✅ .specify/templates/tasks-template.md (validated - task categorization compatible)
- Follow-up TODOs: Future specs must align with feature level definitions
- Date: 2025-12-27
-->

# Phase I In-Memory Python Todo CLI Application Constitution

## Purpose

This constitution defines the non-negotiable principles, rules, and decision framework for all specifications, plans, and implementations of the Phase I In-Memory Python Todo CLI Application.

**All future specs, plans, and code MUST comply with this document.**

## Project Overview

This project is a Python-based command-line Todo application that demonstrates spec-driven development with Claude Code and Spec-Kit Plus. The application evolves through three feature levels: Basic (core essentials), Intermediate (organization & usability), and Advanced (intelligent features).

**Phase I Scope:**
- Tasks are stored in memory only (no file system or database persistence)
- The application runs entirely in the command line
- Features are implemented progressively across three levels
- Serves as the foundation for future phases that may add persistence, authentication, or cloud sync

**Task Structure Evolution:**
Each task starts with basic fields and expands based on feature level:

**Basic Level:**
- `id`: unique auto-incrementing integer (starting from 1)
- `title`: string (required)
- `description`: string (optional)
- `completed`: boolean (default False)

**Intermediate Level (adds):**
- `priority`: enum ("low", "medium", "high") (optional, default "medium")
- `tags`: list of strings (optional, for categorization)
- `category`: string (optional, alternative to tags)

**Advanced Level (adds):**
- `due_date`: datetime or date (optional)
- `recurrence`: object with frequency and pattern (optional, e.g., "daily", "weekly", "monthly")
- `reminder_enabled`: boolean (default False)
- `reminder_offset`: timedelta (time before due date to notify)

## Feature Progression Roadmap

### Basic Level - Core Essentials (Foundation)

**Required Features:**
1. **Add Task** - Create new tasks with title and optional description
2. **Delete Task** - Remove tasks by ID
3. **Update Task** - Modify task title/description
4. **View Task List** - Display all tasks with status
5. **Mark Complete/Incomplete** - Toggle task completion status

**Success Criteria:**
- Users can perform full CRUD operations on tasks
- Task list displays with clear visual indicators for completion status
- CLI is intuitive and user-friendly
- No crashes on invalid input

### Intermediate Level - Organization & Usability

**Required Features:**
1. **Priorities** - Assign low/medium/high priority to tasks
2. **Tags/Categories** - Organize tasks by custom tags or categories
3. **Search & Filter** - Find tasks by title, description, tags, or priority
4. **Sort** - Order tasks by due date, priority, creation date, or alphabetically

**Success Criteria:**
- Users can organize tasks in multiple dimensions (priority, tags)
- Filtering returns accurate results
- Sorting maintains data integrity
- UI clearly displays organizational metadata

### Advanced Level - Intelligent Features

**Required Features:**
1. **Recurring Tasks** - Support daily, weekly, monthly, and custom recurrence patterns
2. **Due Dates** - Assign due dates to tasks with date validation
3. **Time Reminders** - Notify users before tasks are due (console-based notifications)

**Success Criteria:**
- Recurring tasks auto-generate correctly based on recurrence rules
- Due date validation prevents invalid dates
- Reminder system triggers at appropriate times
- Users can configure reminder offsets (e.g., "1 day before", "2 hours before")

## Core Principles

### I. Simplicity and Readability First

Code MUST be immediately understandable to any Python developer. Avoid clever tricks, over-engineering, or premature optimization.

**Non-Negotiable Rules:**
- No complex abstractions unless absolutely necessary
- Prefer explicit, verbose code over concise but obscure patterns
- No performance optimizations unless there's a measured bottleneck
- Code reviews must verify that any developer can understand the logic in under 2 minutes

**Rationale:** Phase I is a foundation. Clarity enables future developers to extend the system confidently without introducing bugs or needing to reverse-engineer intent.

### II. Clean Code Principles

Follow PEP 8 strictly. Use meaningful variable, function, and class names. Keep functions short and focused on a single responsibility. Prefer explicit logic over implicit behavior.

**Non-Negotiable Rules:**
- PEP 8 compliance is mandatory (enforced by linter)
- Function length MUST NOT exceed 30 lines unless justified in code comments
- Variable names MUST be descriptive (no single-letter names except loop iterators in obvious contexts)
- Each function MUST do one thing only

**Rationale:** Consistent style reduces cognitive load. Short, focused functions are easier to test, debug, and reuse.

### III. Modularity and Extensibility

Design decisions MUST support future phases. Adding persistence later MUST NOT require major refactoring. Business logic MUST be decoupled from CLI presentation.

**Non-Negotiable Rules:**
- No file I/O or database code in business logic classes (Phase I)
- Task storage mechanism MUST be abstracted behind a clear interface
- CLI code MUST NOT contain business logic (no data manipulation in presentation layer)
- All dependencies MUST flow inward (CLI → Business Logic → Data Models)

**Rationale:** Future phases will add file/database persistence. If business logic is tightly coupled to in-memory storage, refactoring will be expensive and risky. Clean separation ensures we can swap storage implementations without touching core logic.

## Technical Principles

### Language and Runtime

- **Python Version:** 3.13+ (REQUIRED)
- **Dependencies:** Only Python standard library allowed in Phase I
- **No external dependencies** until explicitly approved in future phases

**Rationale:** Standard library ensures zero setup friction and maximum portability. Future phases may introduce dependencies, but Phase I must remain dependency-free.

### Type Safety

- **Type hints are MANDATORY everywhere** (functions, methods, class attributes)
- Use `from __future__ import annotations` if forward references are needed
- Public interfaces MUST have clear, explicit types

**Rationale:** Type hints serve as inline documentation and enable static analysis tools to catch bugs early. They make refactoring safer in future phases.

### Documentation

- **Every module, class, and function MUST include a docstring**
- Docstrings MUST explain intent, not restate obvious code
- Use triple-quoted strings with proper formatting (Google or NumPy style)

**Rationale:** Self-documenting code is a myth. Docstrings explain "why" decisions were made, which is invisible from code alone.

## Project Structure (Required)

All source code MUST live under the `src/` directory.

**Required Layout:**

```
src/
├── __main__.py OR main.py     # Application entry point
├── task.py                    # Task data model
├── todo_app.py                # Core business logic
├── cli.py                     # CLI input/output handling (if separated)
```

**Rules:**
- Use proper imports (no sys.path hacks)
- No logic should live directly in the entry point (only initialization and CLI loop)
- CLI code MUST NOT contain business logic

**Rationale:** This structure enforces separation of concerns and makes the codebase predictable. New developers can locate functionality immediately.

## Architecture Rules

### Single Responsibility Principle (Strict Enforcement)

**Required Separation:**
- **Data Models (task.py):** Define the Task class, no business logic
- **Business Logic (todo_app.py):** TodoApp/TodoManager class with CRUD operations
- **Presentation (cli.py):** CLI input/output, menu rendering, user interaction

**Rationale:** Mixing concerns makes testing impossible and future changes fragile. Each layer can evolve independently.

### State Management

- **In-memory storage only** (Phase I constraint)
- Use a `list` of Task objects managed by a single controller class
- **No global mutable state** (e.g., no module-level lists)
- State MUST be passed explicitly through objects

**Rationale:** Global state makes testing impossible and creates hidden dependencies. Explicit state passing makes data flow transparent.

### ID Management

- Task IDs MUST auto-increment
- IDs MUST start at 1
- IDs MUST NEVER be reused during runtime

**Rationale:** Predictable ID behavior simplifies debugging and user experience. Reusing IDs after deletion would confuse users.

## CLI Behavior Requirements

### Interactive Menu Loop

- Display a menu with available commands
- User-friendly prompts and output
- Graceful handling of invalid input (no crashes)
- Progressive feature disclosure (advanced commands shown only when relevant)

**Basic Level Commands (Required First):**
- `add` — Add a new task (title and description)
- `list` — Show all tasks
- `update <id>` — Update task title/description
- `delete <id>` — Delete a task
- `complete <id>` / `incomplete <id>` — Toggle task completion status
- `quit` / `exit` — Exit the application

**Intermediate Level Commands (Added Second):**
- `priority <id> <low|medium|high>` — Set task priority
- `tag <id> <tag1,tag2,...>` — Add tags to a task
- `filter <field> <value>` — Filter tasks (e.g., `filter priority high`, `filter tag work`)
- `search <query>` — Search tasks by title/description
- `sort <field>` — Sort tasks by priority, due_date, or title

**Advanced Level Commands (Added Third):**
- `due <id> <YYYY-MM-DD>` — Set due date for a task
- `recur <id> <daily|weekly|monthly>` — Make task recurring
- `remind <id> <offset>` — Enable reminder with offset (e.g., "1 day", "2 hours")
- `upcoming` — Show tasks due soon

### Output Rules

- Display task status clearly:
  - `[x]` for completed tasks
  - `[ ]` for incomplete tasks
- Show priority with color or symbols:
  - `!!!` for high priority
  - `!!` for medium priority
  - `!` for low priority
- Display due dates in human-readable format (e.g., "Due: Tomorrow", "Due: Jan 15")
- Lists MUST be formatted and readable (aligned columns, clear separators)
- Tag display: `#tag1 #tag2` format

**Rationale:** Consistent output patterns reduce user cognitive load and make the tool feel polished. Progressive disclosure prevents overwhelming users with advanced features before they need them.

## Error Handling Rules

- Invalid input MUST result in helpful messages (e.g., "Invalid task ID. Please enter a number.")
- Missing task IDs MUST be handled gracefully (e.g., "Task #5 not found.")
- NEVER expose stack traces to the user
- Validation belongs in business logic, not the CLI

**Rationale:** Crashes destroy user trust. Helpful error messages turn confusion into learning opportunities.

## Testing Readiness

- Code MUST be designed to be unit-testable
- Business logic MUST be testable without invoking the CLI
- Avoid tightly coupled `input()` / `print()` calls in core logic

**Rationale:** Even though Phase I may not include tests, the architecture must support testing. Future phases will add tests, and retroactively decoupling code is expensive.

## Documentation Requirements

### README.md (Required)

MUST include:
- Project overview and purpose
- Python version requirement (3.13+)
- Setup instructions using `uv` package manager
- How to run the application
- Command reference (list of supported commands)

**Rationale:** README is the first touchpoint for new users/developers. Missing setup instructions create friction and support burden.

## Governance

### Amendment Procedure

1. Amendments MUST be proposed with rationale and impact analysis
2. Amendments MUST be approved before implementation begins
3. Version MUST be incremented according to semantic versioning:
   - **MAJOR**: Backward-incompatible governance/principle removals or redefinitions
   - **MINOR**: New principle/section added or materially expanded guidance
   - **PATCH**: Clarifications, wording, typo fixes, non-semantic refinements
4. All dependent templates and documentation MUST be updated to reflect changes

### Versioning Policy

- Constitution version follows semantic versioning (MAJOR.MINOR.PATCH)
- All specs, plans, and code reviews MUST reference the constitution version they comply with

### Compliance Review

- All PRs and design reviews MUST verify compliance with this constitution
- Complexity violations MUST be justified and documented
- Deviations require explicit approval and ADR (Architecture Decision Record)

**Enforcement:** Non-compliance blocks merges. No exceptions.

## Progressive Implementation Strategy

### Phase Enforcement Rules

1. **Basic Level MUST be fully implemented and tested before Intermediate**
   - All Basic commands functional
   - Error handling complete
   - User experience polished

2. **Intermediate Level MUST be fully implemented before Advanced**
   - Priority, tags, search, filter, and sort working
   - Data model extended appropriately
   - Backward compatibility maintained with Basic features

3. **Advanced Level requires robust foundation**
   - Due dates and recurrence patterns validated
   - Reminder system architecture designed for future extensibility
   - Console notifications tested across platforms

**Rationale:** Progressive implementation ensures each level is production-ready before adding complexity. This prevents half-built features and maintains codebase stability.

### Backward Compatibility Rules

- New features MUST NOT break existing commands
- Task data model MUST support optional fields gracefully
- CLI MUST handle tasks created in earlier levels without errors
- Default values MUST be sensible for all optional fields

**Example:** A task created in Basic Level (no priority) MUST display correctly when Intermediate Level commands are added.

---

**Version**: 1.1.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-27
