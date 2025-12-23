---
description: "Task list for Phase I Todo app implementation"
---

# Tasks: The Evolution of Todo - Phase I In-Memory CLI Todo App

**Input**: Design documents from `specs/history/todo-app-phase-i/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure under /src with models, services, and cli directories
- [ ] T002 Initialize Python 3.13+ project with proper pyproject.toml configuration
- [ ] T003 [P] Create empty files: src/models/todo.py, src/services/todo_service.py, src/cli/todo_cli.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Todo data model with id, text, and completed attributes in src/models/todo.py
- [ ] T005 Create TodoList class for in-memory storage in src/models/todo.py
- [ ] T006 Create main.py entry point that initializes the application
- [ ] T007 Create basic CLI structure in src/cli/todo_cli.py with main loop

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view existing todos in the console interface

**Independent Test**: Run the console app, add a todo, and verify it appears in the view list

### Implementation for User Story 1

- [ ] T008 [P] [US1] Implement Todo constructor and string representation in src/models/todo.py
- [ ] T009 [P] [US1] Implement TodoList.add_todo() method in src/models/todo.py
- [ ] T010 [P] [US1] Implement TodoList.get_all_todos() method in src/models/todo.py
- [ ] T011 [US1] Implement TodoService.add_todo() method in src/services/todo_service.py
- [ ] T012 [US1] Implement TodoService.get_all_todos() method in src/services/todo_service.py
- [ ] T013 [US1] Implement CLI 'Add Todo' functionality in src/cli/todo_cli.py
- [ ] T014 [US1] Implement CLI 'View Todos' functionality in src/cli/todo_cli.py
- [ ] T015 [US1] Add input validation for todo text in CLI layer

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Todos (Priority: P2)

**Goal**: Enable users to update and delete existing todos

**Independent Test**: Add a todo, update its text, verify the change. Also add a todo and delete it, verify it's removed.

### Implementation for User Story 2

- [ ] T016 [P] [US2] Implement TodoList.update_todo() method in src/models/todo.py
- [ ] T017 [P] [US2] Implement TodoList.delete_todo() method in src/models/todo.py
- [ ] T018 [US2] Implement TodoService.update_todo() method in src/services/todo_service.py
- [ ] T019 [US2] Implement TodoService.delete_todo() method in src/services/todo_service.py
- [ ] T020 [US2] Implement CLI 'Update Todo' functionality in src/cli/todo_cli.py
- [ ] T021 [US2] Implement CLI 'Delete Todo' functionality in src/cli/todo_cli.py
- [ ] T022 [US2] Add input validation for todo ID and text in CLI layer

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todos Complete/Incomplete (Priority: P3)

**Goal**: Enable users to mark todos as complete or incomplete

**Independent Test**: Add a todo, mark it complete, verify status change. Then mark it incomplete, verify status change.

### Implementation for User Story 3

- [ ] T023 [P] [US3] Implement TodoList.mark_todo() method in src/models/todo.py
- [ ] T024 [US3] Implement TodoService.mark_todo() method in src/services/todo_service.py
- [ ] T025 [US3] Implement CLI 'Mark Todo' functionality in src/cli/todo_cli.py
- [ ] T026 [US3] Add input validation for todo ID and status in CLI layer

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T027 [P] Add comprehensive error handling and user-friendly messages across all layers
- [ ] T028 [P] Add input validation and edge case handling (empty lists, invalid IDs)
- [ ] T029 [P] Improve CLI menu navigation and user experience
- [ ] T030 [P] Add README.md with usage instructions
- [ ] T031 [P] Add CLAUDE.md aligned with specification
- [ ] T032 Verify all features against specification requirements
- [ ] T033 Run manual tests to validate all functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI interface
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

---