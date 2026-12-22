---
id: 006
title: Log file for each run
area: logging
priority: medium
status: open
---

# Log file for each run

## Context

The only record of who was graded, skipped or failed is the terminal history.

## Acceptance criteria

- Each run writes a timestamped file under `logs/`.
- It records the assignment, the mode (dry run or live), each student's outcome and word count, and the summary.
- A run that crashes partway still leaves the entries written up to that point.
- `logs/` is added to `.gitignore`, since the files contain student names.
- The API token never appears in a log.
