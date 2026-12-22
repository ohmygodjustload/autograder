---
id: 001
title: Command-line arguments and assignment URL
area: cli
priority: high
status: done
---

# Command-line arguments and assignment URL

## Context

`COURSE_ID`, `ASSIGNMENT_ID`, `WORD_COUNT_MIN` and `SCORE_TO_GIVE` were hardcoded in `autograder.py`, so every new assignment required a code edit.

## Acceptance criteria

- Accept an assignment URL (`https://uwlac.instructure.com/courses/<course_id>/assignments/<assignment_id>`) and take both IDs from it.
- Accept `--min-words` and `--points`, defaulting to 100 and 1.
- A missing or malformed URL fails with a clear message before any API call.
- No IDs remain hardcoded in the script.
- Unit tests for URL parsing, including trailing slashes and query strings.

## Notes

- Uses `argparse`.
- Also accepts a graded discussion link (`/courses/<course_id>/discussion_topics/<id>`) and looks up its assignment ID.
- A missing `CANVAS_TOKEN` fails with a clear message. `--help` works without a token.
