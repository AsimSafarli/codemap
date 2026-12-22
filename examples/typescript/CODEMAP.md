# Code map: typescript

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `package.json` — npm manifest: Express API with TypeScript.

## src/
- `app.ts` — Builds the Express app and mounts the API routes. → notes/notes.routes.ts, shared/error-handler.ts ←1
- `server.ts` — Starts the HTTP server on the configured port. → app.ts, config/env.ts

## src/config/
- `env.ts` — Reads environment variables with defaults. ←1

## src/notes/
- `note.types.ts` — Note type definition. ←2
- `notes.repo.ts` — In-memory note storage. → note.types.ts ←1
- `notes.routes.ts` — HTTP routes for listing and creating notes. → notes.service.ts ←1
- `notes.service.ts` — Note business logic: list and add notes. → note.types.ts, notes.repo.ts ←1

## src/shared/
- `error-handler.ts` — Express middleware that turns errors into JSON 500 responses. ←1
