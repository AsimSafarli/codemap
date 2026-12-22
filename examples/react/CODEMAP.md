# Code map: react

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `package.json` — npm manifest: React + Vite app.

## src/
- `App.tsx` — Root component: note form above the note list. → components/NoteForm.tsx, components/NoteList.tsx, hooks/useNotes.ts ←1
- `main.tsx` — Mounts the React app into #root. → App.tsx, styles.css
- `styles.css` — Global styles. ←1

## src/api/
- `client.ts` — Fetch wrapper for the notes API and the Note type. ←2

## src/components/
- `NoteForm.tsx` — Text input and button that add a note. ←1
- `NoteList.tsx` — Renders the list of notes. → ../api/client.ts ←1

## src/hooks/
- `useNotes.ts` — Hook that loads notes from the API and adds new ones. → ../api/client.ts ←1
