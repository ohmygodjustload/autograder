---
id: 005
title: requirements.txt
area: infra
priority: low
status: open
---

# requirements.txt

## Context

Dependencies are only listed as `pip install` commands in the README.

## Acceptance criteria

- `requirements.txt` lists `requests`, `python-dotenv` and `pytest`.
- `pip install -r requirements.txt` is enough to run the script and the tests.
- The README uses that command.
