# Code map: rust

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `Cargo.toml` — Crate manifest.

## src/
- `main.rs` — Entry point: adds a note and prints all notes. → model.rs, store/memory.rs, store/mod.rs
- `model.rs` — Note struct. ←2

## src/store/
- `memory.rs` — Vec-backed note store. → ../model.rs ←2
- `mod.rs` — Store module: declares the backends. → memory.rs ←1
