# Code map: shell

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `config.sh` — Sets the path of the notes file. ←1
- `notes.sh` — CLI entry point: `add <text>` or `list`. → config.sh, lib/storage.sh

## lib/
- `storage.sh` — Appends to and prints the notes file. ←1
