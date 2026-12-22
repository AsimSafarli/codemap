# Code map: python

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `pyproject.toml` — Project metadata and dependencies.

## notes/
- `__init__.py` — Package marker.
- `main.py` — FastAPI app with the notes endpoints. → models.py, service.py
- `models.py` — Pydantic models for notes. ←3
- `repo.py` — In-memory note storage. → models.py ←1
- `service.py` — Note logic on top of the repository. → models.py, repo.py ←1
