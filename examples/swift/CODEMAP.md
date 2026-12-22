# Code map: swift

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `Package.swift` — Swift package manifest.

## Sources/Notes/
- `Note.swift` — Note struct.
- `NoteStore.swift` — In-memory note store.
- `main.swift` — Entry point: adds a note and prints all notes.
