# Code map: web

Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a package folder) · ←N = imported by N files.
Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`


## ./
- `index.html` — Page shell: loads the stylesheet and the app script. → css/main.scss, js/app.js

## css/
- `_variables.scss` — Shared style variables. ←2
- `main.scss` — Main stylesheet; pulls in variables and the list styles. → _variables.scss, components/_list.scss ←1

## css/components/
- `_list.scss` — Styles for the notes list. → ../_variables.scss ←1

## js/
- `app.js` — Renders notes into the #notes list. → dom.js, storage.js ←1
- `dom.js` — Tiny helper that creates an element with text. ←1
- `storage.js` — Reads notes from localStorage. ←1
