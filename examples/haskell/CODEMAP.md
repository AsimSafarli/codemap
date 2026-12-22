# Code map: haskell

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `notes.cabal` — Cabal package description.

## src/
- `Main.hs` — Entry point: adds a note and prints all notes. → Notes/Store.hs, Notes/Types.hs

## src/Notes/
- `Store.hs` — Pure list-based note store. → Types.hs ←1
- `Types.hs` — Note data type. ←2
