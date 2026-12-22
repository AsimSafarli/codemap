# Code map: zig

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `build.zig` — Build script for the notes executable.

## src/
- `main.zig` — Entry point: adds a note and prints the count. → store.zig
- `note.zig` — Note struct. ←1
- `store.zig` — ArrayList-backed note store. → note.zig ←1
