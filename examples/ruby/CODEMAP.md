# Code map: ruby

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `Gemfile` — Gem dependencies.
- `app.rb` — Sinatra app with the notes endpoints. → lib/notes/store.rb

## lib/notes/
- `note.rb` — Note value object. ←1
- `store.rb` — In-memory note store. → note.rb ←1
