# Code map: kotlin

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `build.gradle.kts` — Gradle build file.

## src/main/kotlin/com/example/notes/
- `Main.kt` — Entry point: adds a note and prints all notes. → data/NoteRepository.kt, domain/Note.kt

## src/main/kotlin/com/example/notes/data/
- `NoteRepository.kt` — In-memory list of notes. → ../domain/Note.kt ←1

## src/main/kotlin/com/example/notes/domain/
- `Note.kt` — Note data class. ←2
