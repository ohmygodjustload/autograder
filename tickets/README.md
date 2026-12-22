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

None yet.

## Unimplemented: concrete

| ID | Title | Area | Priority | Plan |
|----|-------|------|----------|------|
| [001](unimplemented/concrete/001-command-line-arguments.md) | Command-line arguments and assignment URL | cli | high | none |
| [002](unimplemented/concrete/002-dry-run-by-default.md) | Dry run by default | cli | high | none |
| [003](unimplemented/concrete/003-config-file.md) | Config file for usual settings | config | medium | none |
| [004](unimplemented/concrete/004-readme-and-docstrings.md) | README refresh and docstrings | docs | high | none |
| [005](unimplemented/concrete/005-requirements-file.md) | requirements.txt | infra | low | none |
| [006](unimplemented/concrete/006-run-log.md) | Log file for each run | logging | medium | none |

## Unimplemented: future

None yet.

## Suggested order to plan and build

Plan each ticket right before building it, so the plan reflects the code as it is then.

| Step | Ticket | Why here |
|------|--------|----------|
| 1 | 002 | Safety first: the script currently posts real grades unless `DRY_RUN` is edited. |
| 2 | 005 | Very small, and makes setup one command. |
| 3 | 001 | Removes the need to edit code for each assignment. Extends the argument parser from 002. |
| 4 | 003 | Defaults that the arguments from 001 can override. |
| 5 | 006 | Builds on the settled run options. |
| 6 | 004 | Documents how things work once the changes above are in. |
