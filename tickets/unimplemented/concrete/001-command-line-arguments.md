---
id: 001
title: Command-line arguments and assignment URL
area: cli
priority: high
status: open
---

# Command-line arguments and assignment URL

## Context

`COURSE_ID`, `ASSIGNMENT_ID`, `WORD_COUNT_MIN` and `SCORE_TO_GIVE` are hardcoded in `autograder.py`, so every new assignment requires a code edit.

## Acceptance criteria

- Accept an assignment URL (`https://uwlac.instructure.com/courses/<course_id>/assignments/<assignment_id>`) and take both IDs from it.
- Accept `--min-words` and `--points`, defaulting to 100 and 1.
- A missing or malformed URL fails with a clear message before any API call.
- No IDs remain hardcoded in the script.
- Unit tests for URL parsing, including trailing slashes and query strings.

## Notes

- Use `argparse` from the standard library.
- `grade_submission` reads the global `COURSE_ID`; pass the course ID in as a parameter instead.
