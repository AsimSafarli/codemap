# Code map: c

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `Makefile` — Builds the notes binary.

## include/
- `notes.h` — Public API: note struct and note functions. ←2

## src/
- `main.c` — Entry point: adds notes from argv and prints them. → ../include/notes.h
- `notes.c` — Fixed-size note array with add and print. → ../include/notes.h, util/strbuf.h

## src/util/
- `strbuf.c` — Safe string copy that always null-terminates. → strbuf.h
- `strbuf.h` — Declares the safe string copy helper. ←2
