---
id: 004
title: README refresh and docstrings
area: docs
priority: high
status: done
---

# README refresh and docstrings

## Context

Coming back to the project meant re-reading the code to understand it. The example IDs in `README.md` no longer matched `autograder.py`.

## Acceptance criteria

- "How to run it" is at the top of the README.
- A three-line "How it works": fetch submissions, count words, post grades.
- Setup and usage match the current code, with no stale IDs.
- Mentions that already-graded submissions are skipped and that failed grade posts are retried.
- Each function in `autograder.py` has a short docstring.
