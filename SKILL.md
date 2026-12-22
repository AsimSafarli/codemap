---
name: codemap
description: Build or refresh CODEMAP.md, a one-line-per-file map of a project (what each file does and which files it imports), so later sessions read the map instead of exploring the code. Use for "/codemap", "make a code map", "map this project", "which file depends on which", or when a project has no CODEMAP.md and you are about to explore it widely.
---

# codemap

Goal: spend tokens once on a compact map so future sessions skip exploring.

Works for any language. Imports are detected for JS/TS/Vue/Svelte, Python, Dart, Go, Java/Kotlin/Scala, C#, C/C++/Obj-C, Rust, Ruby, PHP, Elixir, Lua, Haskell, Zig, R, Julia, Perl, Shell, CSS/SCSS/Less and HTML. Other code files (Swift, SQL, Prisma, GraphQL, Proto, Terraform...) are listed without arrows. A dependency ending in `/` is a package folder (Go, C# namespaces, Java packages).

## Steps

1. Run the script from the project root (it does the import graph without reading files into your context):
   ```bash
   python3 ~/.claude/skills/codemap/codemap.py .
   ```
   It writes `CODEMAP.md` and prints JSON with `todo_new` (no description yet) and `review_changed` (content changed since the last description).
   - Over ~300 files: make one map per module (`codemap.py src/modules/auth`) instead of one giant map; a map over ~40 KB costs more to read than it saves.
2. For each file in `todo_new`, write ONE short sentence (max ~12 words, in English) on what it does.
   - Read only the first ~40 lines (`Read` with `limit: 40`), never the whole file. Many files are clear from name + imports alone: describe those without reading.
   - Batch: work through files directory by directory. Do NOT use subagents for this.
3. For `review_changed`, update the sentence only if it is now wrong (check the top ~40 lines).
4. Replace each `TODO` in `CODEMAP.md` with its sentence using `Edit`. Keep the `→` and `←` parts unchanged. Hashes live in `.codemap-hashes.json`; leave that file alone.
5. Make sure the project's `CLAUDE.md` contains this block (create the file if missing, add once):
   ```
   ## Code map
   - Find files via CODEMAP.md first (Grep it; read it whole only if small); open only the files you need, with offset/limit when large.
   - After adding, deleting or renaming files, run `python3 ~/.claude/skills/codemap/codemap.py .` and fill any TODO lines.
   ```
6. Report in one or two lines: number of files mapped, how many descriptions written.

## Rules
- Map lines must stay short: the map is read often, so every extra word costs tokens in every session.
- Never paste the whole map into chat.
