# Tickets

The folder a ticket lives in tells you its state and kind. Moving a ticket between folders is the only bookkeeping needed, apart from the table row and the `status:` line in the ticket file.

| Folder | Meaning |
|--------|---------|
| `implemented/` | Done and merged. Kept for history. |
| `unimplemented/concrete/` | Scoped code or tooling changes with acceptance criteria. Can be planned and built as they stand. |
| `unimplemented/future/` | Expansion ideas and research. Need a decision or validation before any code. |

When a ticket is finished: set `status: done`, move it to `implemented/`, and update its row below.

Status values: `open`, `in_progress`, `done`.

## Implemented

| ID | Title | Area | Priority |
|----|-------|------|----------|
| [001](implemented/001-command-line-arguments.md) | Command-line arguments and assignment URL | cli | high |
| [002](implemented/002-dry-run-by-default.md) | Dry run by default | cli | high |
| [004](implemented/004-readme-and-docstrings.md) | README refresh and docstrings | docs | high |
| [005](implemented/005-requirements-file.md) | requirements.txt | infra | low |

## Unimplemented: concrete

| ID | Title | Area | Priority | Plan |
|----|-------|------|----------|------|
| [003](unimplemented/concrete/003-config-file.md) | Config file for usual settings | config | medium | none |
| [006](unimplemented/concrete/006-run-log.md) | Log file for each run | logging | medium | none |

## Unimplemented: future

None yet.

## Suggested order to plan and build

Plan each ticket right before building it, so the plan reflects the code as it is then.

| Step | Ticket | Why here |
|------|--------|----------|
| 1 | 006 | A run log helps if a student disputes a grade. The command-line options it would record are already in place. |
| 2 | 003 | Optional. Defaults that `--min-words` and `--points` can still override. |
