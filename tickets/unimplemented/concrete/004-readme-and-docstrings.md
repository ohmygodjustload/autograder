---
id: 004
title: README refresh and docstrings
area: docs
priority: high
status: in_progress
---

# README refresh and docstrings

## Context

Coming back to the project means re-reading the code to understand it. The example IDs in `README.md` no longer match `autograder.py`.

The README was rewritten for handoff to the next TA. Docstrings are still to do, and the README needs another pass if tickets 001 to 003, 005 or 006 change how the script is used.

## Acceptance criteria

- "How to run it" is at the top of the README.
- A three-line "How it works": fetch submissions, count words, post grades.
- Setup and usage match the current code, with no stale IDs.
- Mentions that already-graded submissions are skipped and that failed grade posts are retried.
- Each function in `autograder.py` has a short docstring.
