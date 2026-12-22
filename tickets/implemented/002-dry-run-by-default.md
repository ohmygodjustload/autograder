---
id: 002
title: Dry run by default
area: cli
priority: high
status: done
---

# Dry run by default

## Context

Whether grades were posted depended on the `DRY_RUN` constant in `autograder.py`. It was easy to leave it set to `False` and post real grades by accident.

## Acceptance criteria

- Running the script with no flags posts nothing to Canvas.
- Only `--live` posts grades.
- The `DRY_RUN` constant is removed.
- The mode (dry run or live) is printed at the start and in the summary.
- Dry run output says "would grade", not "Graded".
- A test confirms that no PUT request is made without `--live`.
