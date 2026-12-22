# Code map: java

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `pom.xml` — Maven build file.

## src/main/java/com/example/notes/
- `App.java` — Entry point: creates the service and prints the notes. → repo/InMemoryNoteRepo.java, service/NoteService.java

## src/main/java/com/example/notes/model/
- `Note.java` — Note record. ←3

## src/main/java/com/example/notes/repo/
- `InMemoryNoteRepo.java` — NoteRepo backed by an ArrayList. → ../model/Note.java ←1
- `NoteRepo.java` — Interface for note storage. → ../model/Note.java ←1

## src/main/java/com/example/notes/service/
- `NoteService.java` — Note logic on top of a NoteRepo. → ../model/Note.java, ../repo/NoteRepo.java ←1
