# Examples

Each folder is a small notes app written in one language, with the `CODEMAP.md` that codemap produces for it. The import arrows come from `codemap.py`. The one-sentence descriptions are what Claude fills in.

| Example | Language / stack | What it shows |
|---|---|---|
| [typescript](typescript/CODEMAP.md) | TypeScript, Express | ESM imports written as `./x.js` that point at `x.ts`, type-only imports |
| [react](react/CODEMAP.md) | React, Vite | the `@/` path alias, CSS imported from a component |
| [python](python/CODEMAP.md) | Python, FastAPI | relative imports (`from .models`) and absolute ones (`from notes import repo`) |
| [go](go/CODEMAP.md) | Go | module import paths resolved to package folders (`internal/store/`) |
| [java](java/CODEMAP.md) | Java, Maven | package imports under `src/main/java` |
| [kotlin](kotlin/CODEMAP.md) | Kotlin, Gradle | package imports under `src/main/kotlin` |
| [csharp](csharp/CODEMAP.md) | C#, .NET minimal API | `using` namespaces resolved to folders (`Models/`, `Services/`) |
| [c](c/CODEMAP.md) | C, Make | `#include "…"` relative to the file and to `include/` |
| [rust](rust/CODEMAP.md) | Rust, Cargo | `mod x;`, `mod.rs`, `use crate::…` |
| [ruby](ruby/CODEMAP.md) | Ruby, Sinatra | `require_relative` |
| [php](php/CODEMAP.md) | PHP, Composer | PSR-4 `use App\…` mapped to `src/`, `require_once __DIR__ . '…'` |
| [dart](dart/CODEMAP.md) | Dart, Flutter | `package:` imports and relative imports |
| [swift](swift/CODEMAP.md) | Swift, SwiftPM | no arrows: Swift files in one module use each other without imports |
| [elixir](elixir/CODEMAP.md) | Elixir, Mix | `alias Notes.Store` mapped to `lib/notes/store.ex` |
| [lua](lua/CODEMAP.md) | Lua | dotted `require("notes.store")` |
| [haskell](haskell/CODEMAP.md) | Haskell, Cabal | `import Notes.Types` mapped to `src/Notes/Types.hs` |
| [zig](zig/CODEMAP.md) | Zig | `@import("store.zig")` |
| [shell](shell/CODEMAP.md) | Bash | `source` and `.` |
| [web](web/CODEMAP.md) | HTML, SCSS, JavaScript | `<script src>`, `<link href>`, SCSS `@use` with `_partials` |

To regenerate a map, run this from the repository root:

```bash
python3 codemap.py examples/go
```

The descriptions are kept. A run also writes `.codemap-hashes.json` in the example folder. That file is not committed here, so the next run reports every file under `review_changed`.
