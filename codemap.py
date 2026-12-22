#!/usr/bin/env python3
"""Build or refresh CODEMAP.md: one line per source file with a short description and its local imports.

Usage: python3 codemap.py [project_dir] [--max-files N]
- Keeps descriptions that already exist in CODEMAP.md.
- New or changed files get "TODO"; the script prints them so Claude can fill in one sentence each.

Import detection (local project files only; libraries are ignored):
JS/TS/Vue/Svelte/Astro, Python, Dart, Go, Java/Kotlin/Scala/Groovy, C#, C/C++/Obj-C, Rust, Ruby, PHP,
Elixir, Lua, Haskell, Zig, R, Julia, Perl, Shell, CSS/SCSS/Less/Stylus, HTML.
Swift has no file-level imports (one module = one target), so Swift files are listed without arrows.
"""
import os, re, sys, subprocess, json, hashlib

SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "out", "coverage",
             "venv", ".venv", "env", "__pycache__", ".dart_tool", "Pods", ".gradle", "target", ".turbo",
             ".cache", "vendor", ".expo", ".idea", ".vscode", ".claude", "migrations", "__snapshots__",
             "fixtures", "generated", "__generated__", "bin", "obj", "DerivedData", ".build", "_build",
             "deps", "zig-cache", "zig-out", "bower_components", ".pytest_cache", ".mypy_cache", "site-packages"}

LANG = {}
for fam, exts in {
    "js": ".js .jsx .ts .tsx .mjs .cjs .mts .cts .vue .svelte .astro",
    "py": ".py .pyi",
    "dart": ".dart",
    "go": ".go",
    "jvm": ".java .kt .kts .scala .groovy",
    "cs": ".cs",
    "c": ".c .h .cc .cpp .cxx .hpp .hh .hxx .m .mm .ino",
    "rs": ".rs",
    "rb": ".rb .rake",
    "php": ".php",
    "ex": ".ex .exs",
    "lua": ".lua",
    "hs": ".hs",
    "zig": ".zig",
    "r": ".r .R",
    "jl": ".jl",
    "pl": ".pl .pm",
    "sh": ".sh .bash .zsh",
    "css": ".css .scss .sass .less .styl",
    "html": ".html .htm",
    "swift": ".swift",
    "other": ".csproj .fsproj .vbproj .sln .cabal .gemspec .sql .prisma .graphql .gql .proto .tf .sol .clj .erl .fs .ml .nim .vb .ps1",
}.items():
    for e in exts.split():
        LANG[e] = fam

CONF_NAMES = {"package.json", "pyproject.toml", "requirements.txt", "setup.py", "Dockerfile",
              "docker-compose.yml", "docker-compose.yaml", "pubspec.yaml", "go.mod", "Cargo.toml", "Gemfile",
              "composer.json", "pom.xml", "build.gradle", "build.gradle.kts", "settings.gradle", "mix.exs",
              "CMakeLists.txt", "Makefile", "Package.swift", "tsconfig.json", "vite.config.ts", "vite.config.js",
              "next.config.js", "next.config.mjs", "nuxt.config.ts", "app.json", "angular.json"}
MAP = "CODEMAP.md"
HASHES = ".codemap-hashes.json"

Q = r"""['"]([^'"]+)['"]"""
RX = {
    "js": [re.compile(r"""(?:import|export)\s[^'";]*?from\s+""" + Q), re.compile(r"""import\s+""" + Q),
           re.compile(r"""require\(\s*""" + Q + r"""\s*\)"""), re.compile(r"""import\(\s*""" + Q + r"""\s*\)"""),
           re.compile(r"""<script[^>]+src=""" + Q)],
    "py": [re.compile(r"""^\s*from\s+(\.+[\w.]*|[\w.]+)\s+import\s+([\w, ()*]+)""", re.M),
           re.compile(r"""^\s*import\s+([\w., ]+)""", re.M)],
    "dart": [re.compile(r"""^\s*(?:import|export|part)\s+""" + Q, re.M)],
    "go": [re.compile(r"""^\s*import\s+(?:\w+\s+)?"([^"]+)\"""", re.M),
           re.compile(r"""^\s*(?:\w+\s+|_\s+|\.\s+)?"([^"]+)"\s*$""", re.M)],
    "jvm": [re.compile(r"""^\s*import\s+(?:static\s+)?([\w.]+)""", re.M)],
    "cs": [re.compile(r"""^\s*(?:global\s+)?using\s+(?:static\s+)?(?:\w+\s*=\s*)?([\w.]+)\s*;""", re.M)],
    "c": [re.compile(r"""^\s*#\s*(?:include|import)\s+"([^"]+)\"""", re.M)],
    "rs": [re.compile(r"""^\s*(?:pub(?:\([^)]*\))?\s+)?mod\s+(\w+)\s*;""", re.M),
           re.compile(r"""^\s*(?:pub\s+)?use\s+((?:crate|super|self)::[\w:]+)""", re.M)],
    "rb": [re.compile(r"""require_relative\s*\(?\s*""" + Q), re.compile(r"""require\s*\(?\s*""" + Q),
           re.compile(r"""load\s*\(?\s*""" + Q)],
    "php": [re.compile(r"""(?:require|include)(?:_once)?\s*\(?\s*(?:__DIR__\s*\.\s*)?""" + Q),
            re.compile(r"""^\s*use\s+([\w\\]+)""", re.M)],
    "ex": [re.compile(r"""^\s*(?:alias|import|use|require)\s+([A-Z][\w.]+)""", re.M)],
    "lua": [re.compile(r"""require\s*\(?\s*""" + Q), re.compile(r"""dofile\s*\(?\s*""" + Q)],
    "hs": [re.compile(r"""^\s*import\s+(?:qualified\s+)?([A-Z][\w.]+)""", re.M)],
    "zig": [re.compile(r"""@import\(\s*"([^"]+\.zig)"\s*\)""")],
    "r": [re.compile(r"""source\(\s*""" + Q)],
    "jl": [re.compile(r"""include\(\s*""" + Q)],
    "pl": [re.compile(r"""^\s*(?:use|require)\s+([A-Z][\w:]+)""", re.M), re.compile(r"""require\s+""" + Q)],
    "sh": [re.compile(r"""^\s*(?:source|\.)\s+["']?([^\s"';]+)""", re.M)],
    "css": [re.compile(r"""@(?:import|use|forward)\s+(?:url\()?\s*""" + Q)],
    "html": [re.compile(r"""<(?:script|img|source)[^>]+src=""" + Q),
             re.compile(r"""<link[^>]+href=""" + Q)],
}
TRY_EXT = {
    "js": ["", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".mts", ".vue", ".svelte", ".astro", ".json",
           "/index.ts", "/index.tsx", "/index.js", "/index.jsx", "/index.vue"],
    "py": ["", ".py", ".pyi", "/__init__.py"],
    "dart": ["", ".dart"],
    "rb": ["", ".rb"],
    "php": ["", ".php"],
    "lua": ["", ".lua", "/init.lua"],
    "c": [""],
    "css": ["", ".css", ".scss", ".sass", ".less", ".styl"],
    "sh": ["", ".sh"],
}


def list_files(root):
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "-co", "--exclude-standard"],
                             capture_output=True, text=True, timeout=30)
        if out.returncode == 0 and out.stdout.strip():
            return [f for f in out.stdout.split("\n") if f and not any(p in SKIP_DIRS for p in f.split("/"))
                    and os.path.isfile(os.path.join(root, f))]
    except Exception:
        pass
    res = []
    for d, dirs, fs in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        res += [os.path.relpath(os.path.join(d, f), root) for f in fs]
    return res


def wanted(f):
    base = os.path.basename(f)
    if base in (MAP, HASHES) or base.endswith((".min.js", ".min.css", ".d.ts", ".lock", ".g.dart",
                                               ".freezed.dart", ".pb.go", ".generated.ts")):
        return False
    if re.search(r"(\.|_)(test|spec)\.|_test\.go$|Tests?\.(java|kt|cs|swift)$|^test_.*\.py$", base):
        return False
    return os.path.splitext(f)[1] in LANG or base in CONF_NAMES


def snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


class Index:
    def __init__(self, files):
        self.files = set(files)
        self.dirs = {}       # dir path -> files in it
        self.suffix = {}     # lowercase path-without-ext suffix -> file
        self.dsuffix = {}    # lowercase dir suffix -> dir
        for f in files:
            d = os.path.dirname(f)
            self.dirs.setdefault(d, []).append(f)
            parts = os.path.splitext(f)[0].lower().split("/")
            for i in range(len(parts)):
                self.suffix.setdefault("/".join(parts[i:]), f)
        for d in self.dirs:
            parts = d.lower().split("/") if d else []
            for i in range(len(parts)):
                self.dsuffix.setdefault("/".join(parts[i:]), d)

    def exact(self, base, exts):
        base = os.path.normpath(base)
        if base.startswith(".."):
            return None
        for e in exts:
            if base + e in self.files:
                return base + e
        return None

    def by_suffix(self, dotted, sep="."):
        """com.x.Y / App\\Models\\User / Foo.Bar -> the file whose path ends with com/x/Y.<ext>.

        Tries the longest match first. Leading parts may be dropped (a PSR-4 or package root such as
        `App\\` -> `src/`) and one trailing part may be dropped (an imported member, not a module).
        """
        parts = [p for p in dotted.replace("\\", "/").replace(sep, "/").split("/") if p and p != "*"]
        n = len(parts)
        min_len = 1 if n <= 2 else 2
        for length in range(n, min_len - 1, -1):
            for start in range(0, n - length + 1):
                end = start + length
                if end < n - 1:
                    continue
                key = "/".join(parts[start:end]).lower()
                if key in self.suffix:
                    return self.suffix[key]
        return None

    def dir_suffix(self, path):
        parts = path.strip("/").lower().split("/")
        for i in range(len(parts)):
            key = "/".join(parts[i:])
            if key in self.dsuffix and (i == 0 or len(parts) - i >= 1):
                return self.dsuffix[key] + "/"
        return None


def deps_of(f, text, fam, idx):
    src_dir = os.path.dirname(f)
    out = set()

    def add(x):
        if x and x != f:
            out.add(x)

    for rx in RX.get(fam, []):
        for m in rx.findall(text):
            spec = m[0] if isinstance(m, tuple) else m
            names = m[1] if isinstance(m, tuple) and len(m) > 1 else ""
            if not spec or spec.startswith(("http:", "https:", "//", "data:", "#", "{", "$")):
                continue
            if fam in ("js", "html", "css"):
                spec = spec.split("?")[0].split("#")[0]
                exts = TRY_EXT["js"] + TRY_EXT["css"]
                cands = []
                if spec.startswith("."):
                    cands.append(os.path.join(src_dir, spec))
                elif spec.startswith(("@/", "~/", "#/", "$lib/")):
                    rest = spec.split("/", 1)[1]
                    cands += [os.path.join("src", rest), rest, os.path.join("src/lib", rest)]
                elif spec.startswith("/"):
                    cands += [spec.lstrip("/"), os.path.join("public", spec.lstrip("/"))]
                elif fam != "js" or spec.startswith("src/"):
                    cands.append(os.path.join(src_dir, spec))
                    cands.append(spec)
                for c in list(cands):
                    b, e = os.path.splitext(c)
                    if e in (".js", ".jsx", ".mjs", ".cjs"):
                        cands.append(b)  # ESM: './x.js' points at x.ts
                    if fam == "css":
                        cands.append(os.path.join(os.path.dirname(c), "_" + os.path.basename(c)))
                for c in cands:
                    r = idx.exact(c, exts)
                    if r:
                        add(r)
                        break
            elif fam == "py":
                for s in [x.strip() for x in spec.split(",")]:
                    s = s.split(" as ")[0].strip()
                    if not s:
                        continue
                    if s.startswith("."):
                        dots = len(s) - len(s.lstrip("."))
                        base = src_dir
                        for _ in range(dots - 1):
                            base = os.path.dirname(base)
                        rest = s.lstrip(".").replace(".", "/")
                        cand = os.path.join(base, rest) if rest else base
                        hit = None
                        for n in re.findall(r"\w+", names or ""):  # from . import a, b -> ./a.py
                            hit = idx.exact(os.path.join(cand, n), TRY_EXT["py"])
                            add(hit)
                        if not hit:
                            add(idx.exact(cand, TRY_EXT["py"]))
                    else:
                        hit = None
                        for n in re.findall(r"\w+", names or ""):  # from pkg import mod -> pkg/mod.py
                            h = idx.by_suffix(s + "." + n)
                            if h and h.endswith((".py", ".pyi")) and not h.endswith("__init__.py"):
                                add(h)
                                hit = h
                        if hit:
                            continue
                        hit = idx.by_suffix(s)
                        if not hit and "." not in s:
                            hit = idx.suffix.get(s.lower()) if idx.suffix.get(s.lower(), "").endswith(".py") else None
                        if hit and hit.endswith((".py", ".pyi")):
                            add(hit)
            elif fam == "dart":
                if spec.startswith("dart:"):
                    continue
                if spec.startswith("package:"):
                    rest = spec.split("/", 1)[1] if "/" in spec else ""
                    add(idx.exact(os.path.join("lib", rest), [""]) or idx.by_suffix(rest.rsplit(".", 1)[0], "/"))
                else:
                    add(idx.exact(os.path.join(src_dir, spec), TRY_EXT["dart"]))
            elif fam == "go":
                if "." not in spec.split("/")[0] and "/" not in spec:
                    continue  # stdlib like "fmt"
                add(idx.dir_suffix(spec) if len(spec.split("/")) > 1 else None)
            elif fam in ("jvm", "hs"):
                r = idx.by_suffix(spec)
                if r and LANG.get(os.path.splitext(r)[1]) == fam:
                    add(r)
                elif fam == "jvm":
                    add(idx.dir_suffix(spec.replace(".", "/")) if spec.count(".") >= 2 else None)
            elif fam == "cs":
                if spec.split(".")[0] in ("System", "Microsoft"):
                    continue
                add(idx.by_suffix(spec) or (idx.dir_suffix(spec.replace(".", "/")) if "." in spec else None))
            elif fam == "c":
                add(idx.exact(os.path.join(src_dir, spec), [""]) or idx.exact(spec, [""])
                    or idx.exact(os.path.join("include", spec), [""])
                    or idx.by_suffix(os.path.splitext(spec)[0], "/"))
            elif fam == "rs":
                if "::" not in spec:  # mod foo;
                    stem = os.path.splitext(os.path.basename(f))[0]
                    base = src_dir if stem in ("main", "lib", "mod") else os.path.join(src_dir, stem)
                    add(idx.exact(os.path.join(base, spec), [".rs", "/mod.rs"]))
                else:
                    parts = spec.split("::")
                    root = parts[0]
                    if root == "crate":
                        p = src_dir  # the crate's src/ dir that contains this file
                        while p and os.path.basename(p) != "src":
                            p = os.path.dirname(p)
                        base = p or "src"
                    else:
                        base = src_dir if root == "self" else os.path.dirname(src_dir)
                    segs = parts[1:]
                    while segs:
                        r = idx.exact(os.path.join(base, *segs), [".rs", "/mod.rs"])
                        if r:
                            add(r)
                            break
                        segs = segs[:-1]
            elif fam == "rb":
                add(idx.exact(os.path.join(src_dir, spec), TRY_EXT["rb"]) or idx.exact(os.path.join("lib", spec), TRY_EXT["rb"])
                    or idx.exact(spec, TRY_EXT["rb"]))
            elif fam == "php":
                if "\\" in spec or spec[:1].isupper():
                    r = idx.by_suffix(spec, "\\")
                    if r and r.endswith(".php"):
                        add(r)
                else:
                    add(idx.exact(os.path.join(src_dir, spec.lstrip("/")), TRY_EXT["php"]) or idx.exact(spec, TRY_EXT["php"]))
            elif fam == "ex":
                path = "/".join(snake(p) for p in spec.split("."))
                r = idx.by_suffix(path, "/")
                if r and r.endswith((".ex", ".exs")):
                    add(r)
            elif fam == "lua":
                s = spec.replace(".", "/") if not spec.endswith(".lua") else spec
                add(idx.exact(s, TRY_EXT["lua"]) or idx.exact(os.path.join(src_dir, s), TRY_EXT["lua"])
                    or idx.exact(os.path.join("lua", s), TRY_EXT["lua"]))
            elif fam == "pl":
                if "::" in spec:
                    r = idx.by_suffix(spec, "::")
                    if r and r.endswith(".pm"):
                        add(r)
                else:
                    add(idx.exact(os.path.join(src_dir, spec), [""]))
            else:  # zig, r, jl, sh: path relative to the file, then to the project root
                exts = TRY_EXT.get(fam, [""])
                add(idx.exact(os.path.join(src_dir, spec), exts) or idx.exact(spec, exts))
    return sorted(out)


def parse_existing(path):
    desc = {}
    if not os.path.exists(path):
        return desc
    side = os.path.join(os.path.dirname(path), HASHES)
    try:
        hashes = json.load(open(side)) if os.path.exists(side) else {}
    except Exception:
        hashes = {}
    cur = "."
    line_re = re.compile(r"^- `([^`]+)` — (.*?)(?: → .*?)?(?: ←\d+)?\s*$")
    for line in open(path, encoding="utf-8", errors="ignore"):
        line = line.rstrip("\n")
        if line.startswith("## "):
            cur = line[3:].rstrip("/")
            continue
        m = line_re.match(line)
        if m:
            f = m.group(1) if cur == "." else cur + "/" + m.group(1)
            desc[f] = (m.group(2).strip(), hashes.get(f))
    return desc


ROOT = "."


def main():
    global ROOT
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--max-files" in sys.argv:
        args = [a for a in args if a != sys.argv[sys.argv.index("--max-files") + 1]]
    root = ROOT = os.path.abspath(args[0] if args else ".")
    max_files = int(sys.argv[sys.argv.index("--max-files") + 1]) if "--max-files" in sys.argv else 400

    files = [f for f in list_files(root) if wanted(f)]
    files.sort(key=lambda f: (os.path.basename(f) in CONF_NAMES, f))  # code first, configs last
    if len(files) > max_files:
        print(f"WARNING: {len(files)} files, keeping the first {max_files}. "
              f"Run it per subfolder or raise --max-files.", file=sys.stderr)
        files = files[:max_files]
    files.sort(key=lambda f: (os.path.dirname(f) != "", os.path.dirname(f), f))  # one heading per folder, root first
    idx = Index(files)

    old = parse_existing(os.path.join(root, MAP))
    deps, used_by, hashes, langs = {}, {}, {}, {}
    for f in files:
        try:
            text = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read(300_000)
        except Exception:
            text = ""
        hashes[f] = hashlib.md5(text.encode()).hexdigest()[:8]
        fam = LANG.get(os.path.splitext(f)[1])
        if fam:
            langs[fam] = langs.get(fam, 0) + 1
        deps[f] = deps_of(f, text, fam, idx) if fam in RX else []
        for t in deps[f]:
            used_by.setdefault(t, set()).add(f)

    todo, lines, cur = [], [], None
    lines.append(f"# Code map: {os.path.basename(root)}\n")
    lines.append("Under each `## dir/`: `file` — what it does → local imports (relative to dir; a trailing / is a "
                 "package folder) · ←N = imported by N files.")
    lines.append("Search this (grep) before exploring the code. Refresh: `python3 ~/.claude/skills/codemap/codemap.py .`\n")
    for f in files:
        d = os.path.dirname(f) or "."
        if d != cur:
            lines.append(f"\n## {d}/")
            cur = d
        prev = old.get(f)
        if prev and prev[0] != "TODO":
            desc = prev[0]
            if prev[1] != hashes[f]:
                todo.append((f, "changed"))  # keep the old sentence, list it for review
        else:
            desc = "TODO"
            todo.append((f, "new"))
        dep = ""
        if deps[f]:
            rel = [os.path.relpath(x.rstrip("/"), d) + ("/" if x.endswith("/") else "") for x in deps[f]]
            dep = " → " + ", ".join(rel[:8]) + (f" (+{len(rel) - 8})" if len(rel) > 8 else "")
        n = len(used_by.get(f, ())) + len(used_by.get(os.path.dirname(f) + "/", ()))
        lines.append(f"- `{os.path.basename(f)}` — {desc}{dep}" + (f" ←{n}" if n else ""))

    json.dump(hashes, open(os.path.join(root, HASHES), "w"), indent=0)
    with open(os.path.join(root, MAP), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(json.dumps({"map": os.path.join(root, MAP), "files": len(files), "languages": langs,
                      "todo_new": [f for f, k in todo if k == "new"],
                      "review_changed": [f for f, k in todo if k == "changed"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
