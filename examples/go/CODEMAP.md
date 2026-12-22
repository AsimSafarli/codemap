# Code map: go

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `go.mod` — Go module definition.

## cmd/server/
- `main.go` — Entry point: wires the store and starts the HTTP server. → ../../internal/api/, ../../internal/store/

## internal/api/
- `routes.go` — HTTP handlers for listing and creating notes. → ../store/ ←1

## internal/model/
- `note.go` — Note struct. ←1

## internal/store/
- `store.go` — Thread-safe in-memory note store. → ../model/ ←2
