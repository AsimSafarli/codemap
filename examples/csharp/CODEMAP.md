# Code map: csharp

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `Notes.csproj` — Project file. ←2
- `Program.cs` — Minimal API: registers services and maps the notes endpoints. → Notes.csproj

## Models/
- `Note.cs` — Note record.

## Services/
- `NoteService.cs` — Keeps notes in memory and adds new ones. → ../Notes.csproj
