---
id: 003
title: Config file for usual settings
area: config
priority: medium
status: open
---

# Config file for usual settings

## Context

The Canvas domain, minimum word count and points rarely change, but they live in the code.

## Acceptance criteria

- A `config.toml` file holds the Canvas domain, minimum words and points.
- Command-line options override the file.
- A missing file falls back to the built-in defaults; a malformed file fails with a clear message.
- The API token stays in `.env` and is never read from `config.toml`.

## Notes

- `tomllib` is in the standard library from Python 3.11.
- Related: ticket 001 (command-line arguments).
