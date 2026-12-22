# codemap

A [Claude Code](https://claude.com/claude-code) skill that writes `CODEMAP.md` for your project. The map has one line per file: what the file does, which project files it imports, and how many files import it.

Claude reads the map, or searches it, before it explores your code. It opens only the files it needs, so each session spends fewer tokens and your weekly limit lasts longer.

```markdown
## services/
- `auth.service.ts` — Handles signup, login and token refresh. → ../dto/auth.dto.ts, ../repositories/auth.repository.ts, google-auth.logic.ts ←1
- `google-auth.logic.ts` — Verifies Google ID tokens and maps them to users. ←2
```

- `→` lists the project files this file imports. Paths are relative to the folder heading. A path that ends in `/` is a package folder.
- `←N` means N files import this file.

See [examples/](examples/) for a sample project and its map in 19 languages.

## Why

Most tokens in a coding session go to finding your way around the code. Claude runs searches, opens files, reads whole files, and in a long session it pays for all of that again on every turn. With a map, Claude skips most of this.

- **Imports are found by a script, not by Claude.** A Python script walks the project and parses imports, without an LLM. It handles about 1,200 files in under a second.
- **Claude writes only the sentences.** For each file it writes one short sentence, usually after reading only the first ~40 lines.
- **Refreshing is cheap.** Existing sentences are kept. Only new files, and files whose content changed, are listed for Claude to describe or check.

## Supported languages

Imports are detected for:

| Language | What is detected |
|---|---|
| JavaScript / TypeScript / Vue / Svelte / Astro | `import`, `export … from`, `require()`, dynamic `import()`, `@/` `~/` `$lib/` aliases, ESM `./x.js` → `x.ts` |
| Python | absolute and relative imports (`from .utils import helper`, `from app.models import User`) |
| Dart / Flutter | `import`, `export`, `part`, `package:` URIs |
| Go | module import paths → package folders |
| Java / Kotlin / Scala / Groovy | `import com.acme.service.UserService` |
| C# | `using Acme.Services;` → namespace folders |
| C / C++ / Objective-C | `#include "…"`, `#import "…"` |
| Rust | `mod foo;`, `use crate::…`, `use super::…` |
| Ruby | `require_relative`, `require`, `load` |
| PHP | `use App\Models\User;` (PSR-4), `require` / `include` |
| Elixir | `alias`, `import`, `use`, `require` |
| Lua | `require("a.b")`, `dofile` |
| Haskell | `import [qualified] A.B` |
| Zig, R, Julia, Perl, Shell | `@import`, `source()`, `include()`, `use`/`require`, `source` / `.` |
| CSS / SCSS / Sass / Less / Stylus | `@import`, `@use`, `@forward` (SCSS partials included) |
| HTML | `<script src>`, `<link href>`, `<img src>` |

Swift, SQL, Prisma, GraphQL, Protobuf, Terraform, Solidity and similar files are listed and described, but have no arrows. In Swift, files in the same module use each other without import statements. The other formats have no file-level imports.

Each language has a sample project with its generated map in [examples/](examples/).

Imports of libraries and the standard library are left out. Only links between your own files are shown.

These are skipped: tests (`*.test.*`, `*_test.go`, `test_*.py`, …), generated code (`*.g.dart`, `*.pb.go`, `*.d.ts`, `*.min.js`, …), and folders such as `node_modules`, `vendor`, `dist`, `build`, `target`, `Pods`, `.venv` and `migrations`. When the project is a git repository, `.gitignore` is respected.

## Install

Clone the repository into your Claude Code skills folder:

```bash
git clone https://github.com/AsimSafarli/codemap.git ~/.claude/skills/codemap
```

You need Python 3.8 or newer. The script uses only the standard library, so there is nothing else to install.

## Usage

In Claude Code, open your project and type:

```
/codemap
```

You can also ask in plain words, for example "make a code map of this project". Claude then:

1. Runs `codemap.py`, which writes `CODEMAP.md` and `.codemap-hashes.json`.
2. Writes one sentence for each new file.
3. Adds a short **Code map** section to your project's `CLAUDE.md`. Claude Code loads `CLAUDE.md` in every session, so every future session uses the map first.

### Refreshing

After you add, rename or delete files, ask Claude to refresh the map, or run the script yourself:

```bash
python3 ~/.claude/skills/codemap/codemap.py .
```

The script prints JSON:

```json
{"files": 9, "languages": {"js": 9}, "todo_new": ["services/new-file.ts"], "review_changed": ["auth.routes.ts"]}
```

- `todo_new`: files that have no sentence yet. They show `TODO` in the map.
- `review_changed`: files whose content changed since their sentence was written. The old sentence is kept until Claude confirms it or rewrites it.

### Large projects

A map is only worth it when it is cheaper to read than the code it replaces. Above about 300 files, make one map per module instead of one map for the whole repository:

```bash
python3 ~/.claude/skills/codemap/codemap.py src/modules/auth
python3 ~/.claude/skills/codemap/codemap.py src/modules/billing
```

By default the script maps at most 400 files and prints a warning when it stops there. Use `--max-files N` to change the limit.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Instructions Claude follows when the skill runs |
| `codemap.py` | Lists the files, parses imports and writes the map |
| `CODEMAP.md` | The map, written in your project |
| `examples/` | Sample projects in 19 languages, each with its `CODEMAP.md` |
| `.codemap-hashes.json` | Content hashes, used to detect changed files. It is written in your project. Commit it together with `CODEMAP.md` |

## Limitations

- Imports are found with regular expressions, not a full parser. Unusual import styles, aliases configured in build tools other than the common `@/` and `~/`, and imports built at runtime may be missed.
- C# and Go link to namespace or package folders, not to single files.
- Each line shows at most 8 imports, followed by a `(+N)` count for the rest.

## License

MIT. See [LICENSE](LICENSE).
