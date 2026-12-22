# Code map: elixir

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `mix.exs` — Mix project definition.

## lib/
- `notes.ex` — Public API for adding and listing notes. → notes/note.ex, notes/store.ex

## lib/notes/
- `note.ex` — Note struct. ←1
- `store.ex` — Agent that holds the notes. ←1
