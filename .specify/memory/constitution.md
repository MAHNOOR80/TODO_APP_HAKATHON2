<!--
Sync Impact Report:
- Version change: [initial] → 1.0.0
- Rationale: Initial constitution for Phase I In-Memory Python Todo CLI Application
- Added sections: All core sections (Project Overview, Core Values, Technical Principles, Project Structure, Architecture Rules, CLI Behavior, Error Handling, Testing Readiness, Documentation Requirements, Governance)
- Modified principles: N/A (initial version)
- Removed sections: N/A
- Templates status:
  ✅ .specify/templates/plan-template.md (validated - Constitution Check section compatible)
  ✅ .specify/templates/spec-template.md (validated - requirements alignment compatible)
  ✅ .specify/templates/tasks-template.md (validated - task categorization compatible)
- Follow-up TODOs: None
- Date: 2025-12-25
-->

# Phase I In-Memory Python Todo CLI Application Constitution

## Purpose

This constitution defines the non-negotiable principles, rules, and decision framework for all specifications, plans, and implementations of the Phase I In-Memory Python Todo CLI Application.

**All future specs, plans, and code MUST comply with this document.**

## Project Overview

This project is a simple, console-based Todo application written in Python.

**Phase I Scope:**
- Tasks are stored in memory only (no file system or database persistence)
- The application runs entirely in the command line
- It serves as the foundation for future phases that may add persistence, authentication, or advanced features

**Task Structure:**
Each task consists of:
- `id`: unique auto-incrementing integer (starting from 1)
- `title`: string (required)
- `description`: string (optional)
- `completed`: boolean (default False)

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

**Supported Commands:**
- `add` — Add a new task
- `list` — Show all tasks
- `update <id>` — Update task title/description
- `delete <id>` — Delete a task
- `complete <id>` — Mark task as completed
- `quit` — Exit the application

### Output Rules

- Display task status clearly:
  - `[x]` for completed tasks
  - `[ ]` for incomplete tasks
- Lists MUST be formatted and readable (aligned columns, clear separators)

**Rationale:** Consistent output patterns reduce user cognitive load and make the tool feel polished.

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

---

**Version**: 1.0.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-25
