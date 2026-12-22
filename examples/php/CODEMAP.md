# Code map: php

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `composer.json` — Composer manifest with PSR-4 autoload.
- `config.php` — App settings. ←1

## public/
- `index.php` — Front controller: returns the notes as JSON. → ../config.php, ../src/Controllers/NoteController.php

## src/Controllers/
- `NoteController.php` — Returns notes from the repository as JSON. → ../Repositories/NoteRepository.php ←1

## src/Models/
- `Note.php` — Note model. ←1

## src/Repositories/
- `NoteRepository.php` — In-memory list of notes. → ../Models/Note.php ←1
