# Code map: dart

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `pubspec.yaml` — Flutter package manifest.

## lib/
- `app.dart` — MaterialApp that opens the notes screen. → screens/notes_screen.dart ←1
- `main.dart` — Entry point: runs the app. → app.dart

## lib/data/
- `note_repository.dart` — In-memory note storage. → ../models/note.dart ←1

## lib/models/
- `note.dart` — Note model. ←1

## lib/screens/
- `notes_screen.dart` — Screen that lists notes from the repository. → ../data/note_repository.dart ←1
