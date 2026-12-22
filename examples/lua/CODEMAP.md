# Code map: lua

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `main.lua` — Entry point: adds a note and prints all notes. → notes/store.lua

## notes/
- `note.lua` — Note constructor. ←1
- `store.lua` — Table-backed note store. → note.lua ←1
