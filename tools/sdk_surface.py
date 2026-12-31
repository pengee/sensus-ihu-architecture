#!/usr/bin/env python3
"""Generate the IHU system-interface reference (SDK Tier 1) from PE export tables.

For each DLL/exe given, read its exports (pefile) and demangle the MSVC-decorated
C++ names via the authoritative Windows demangler `dbghelp!UndecorateSymbolNameW`
(ctypes, no external tool). MSVC encodes the FULL signature (access, class,
method, argument types, return type, const) in the decorated name, so this
recovers a real class/method reference with no disassembly. Names + signatures
only — never code bodies (see docs/legal.md).

Emits:
  - a per-module markdown reference page (classes as collapsible blocks),
  - a `<Module>.def` link surface (Sasdallas format: LIBRARY/EXPORTS/decorated),
  - an index page summarising every module processed.

Usage:
  python tools/sdk_surface.py REPO_DIR DLL [DLL ...]
        [--pages-dir docs/reference] [--defs-dir sdk/def]
        [--index docs/reference/index.md] [--title "System interface reference"]

Output is generated — edit tools/sdk_surface.py, not the pages.
"""
import argparse
import ctypes
import datetime as _dt
import os
import re

import pefile

dbghelp = ctypes.windll.dbghelp
UND_NO_LEAD_US = 0x00000001
UND_NO_MS_KW = 0x00000002
UND_NO_ALLOC = 0x00000008
UND_NO_ALLOC_L = 0x00000010
UND_NO_ACCESS = 0x00000200
UND_NO_RET = 0x00000004
UND_NAME_ONLY = 0x00004000
_SIG_FLAGS = UND_NO_LEAD_US | UND_NO_MS_KW | UND_NO_ALLOC | UND_NO_ALLOC_L
# clean qualified name for grouping: no return type, no calling convention, no access
_QUAL_FLAGS = UND_NAME_ONLY | UND_NO_RET | UND_NO_ALLOC_L | UND_NO_ACCESS | UND_NO_LEAD_US

_TMPL_RE = re.compile(r"<[^<>]*>")


def _base_class(key):
    """Collapse template instantiations to the template base name for grouping."""
    prev = None
    while prev != key:
        prev = key
        key = _TMPL_RE.sub("<>", key)
    return key.strip()


def undecorate(name, flags):
    buf = ctypes.create_unicode_buffer(4096)
    n = dbghelp.UnDecorateSymbolNameW(name, buf, 4096, flags)
    return buf.value if n else None


ACCESS_RE = re.compile(r"^(?:public|protected|private):\s*")
CC_RE = re.compile(r"^(__cdecl|__thiscall|__stdcall|__fastcall|__clrcall|__vectorcall)\s+")


def _strip_prefix(s):
    s = ACCESS_RE.sub("", s).strip()
    s = CC_RE.sub("", s).strip()
    return s


def _arglist_cut(s):
    """Return the qualified name with the argument list removed (balanced scan
    from the end, so function-pointer params don't cut early)."""
    s = s.rstrip()
    if not s.endswith(")"):
        return s
    depth = 0
    for i in range(len(s) - 1, -1, -1):
        c = s[i]
        if c == ")":
            depth += 1
        elif c == "(":
            depth -= 1
            if depth == 0:
                return s[:i].strip()
    return s


def read_exports(dll):
    pe = pefile.PE(dll, fast_load=True, max_symbol_exports=0x100000)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]])
    named, ordonly = [], 0
    entry = getattr(pe, "DIRECTORY_ENTRY_EXPORT", None)
    if entry:
        for e in entry.symbols:
            if e.name:
                named.append(e.name.decode("latin1"))
            else:
                ordonly += 1
    return named, ordonly


def classify(named):
    """Return (classes dict, c_exports list, global_functions list, unresolved list).

    classes: class_name -> sorted list of signature strings.
    """
    classes = {}
    c_exports = []
    globals_ = []
    unresolved = []
    for raw in named:
        if not raw.startswith("?"):
            c_exports.append(raw)
            continue
        qual = undecorate(raw, _QUAL_FLAGS)
        sig = undecorate(raw, _SIG_FLAGS)
        if qual is None or sig is None:
            unresolved.append(raw)
            continue
        sig = _strip_prefix(sig)
        key = _strip_prefix(_arglist_cut(qual))
        # global (free) function vs member
        if "::" in key:
            cls = _base_class(key[: key.rfind("::")])
            classes.setdefault(cls, []).append(sig)
        else:
            globals_.append(sig)
    for v in classes.values():
        v.sort(key=str.lower)
    c_exports.sort(key=str.lower)
    globals_.sort(key=str.lower)
    return classes, c_exports, globals_, unresolved


def source_tag(dll):
    n = os.path.normpath(dll).replace("\\", "/")
    for pat in ["RAMIMAGE/modules", "SWDL/modules", "fatout/apl", "fatout"]:
        if pat in n:
            return pat
    return os.path.dirname(n)


def render_page(dll, classes, c_exports, globals_, unresolved, named_n, ordonly):
    stem = os.path.splitext(os.path.basename(dll))[0]
    ts = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    dec = len(named_n) - len(c_exports)
    out = ["# System interface reference: `%s`" % stem, "",
           '??? warning "Generated file — do not edit by hand"',
           "    Regenerate: `python tools/sdk_surface.py . <path-to-%s> --index docs/reference/index.md` "
           "(generated %s)." % (os.path.basename(dll), ts),
           "",
           "Evidence base: IHU 3.2 export table of `%s` (`%s`). C++ names demangled "
           "with `dbghelp!UndecorateSymbolNameW`; **signatures only — no code bodies** "
           "([legal](../legal.md)). This is the framework surface (classes, methods, "
           "signatures, ordinals) — link-level, complementary to the module reports."
           % (os.path.basename(dll), source_tag(dll)),
           "",
           "**%d named exports** = %d decorated C++ + %d undecorated C; "
           "**%d ordinal-only** (unnamed). Grouped into **%d classes**"
           % (len(named_n), dec, len(c_exports), ordonly, len(classes)),
           (" + %d global C++ functions" % len(globals_) if globals_ else "") +
           (" + %d unresolved" % len(unresolved) if unresolved else "") + ".",
           ""]
    if c_exports:
        out += ['??? info "C exports (%d)"' % len(c_exports), ""]
        out += ["    ```"] + ["    %s" % x for x in c_exports] + ["    ```", ""]
    if globals_:
        out += ['??? info "Global C++ functions (%d)"' % len(globals_), ""]
        out += ["    ```"] + ["    %s" % x for x in globals_] + ["    ```", ""]
    out += ["## Classes", ""]
    for cls in sorted(classes, key=lambda c: (-len(classes[c]), c.lower())):
        out += ['??? example "`%s` — %d members"' % (cls, len(classes[cls])), ""]
        out += ["    ```"] + ["    %s" % s for s in classes[cls]] + ["    ```", ""]
    return "\n".join(out) + "\n", stem, dec, len(c_exports), len(classes)


def write_def(dll, named, ordonly_max, defs_dir, stem):
    os.makedirs(defs_dir, exist_ok=True)
    lines = ["LIBRARY %s.dll" % stem if not stem.lower().endswith(".dll") else "LIBRARY %s" % stem,
             "EXPORTS"]
    for raw in named:
        lines.append("    %s" % raw)
    p = os.path.join(defs_dir, stem + ".def")
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    return p


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("repo")
    ap.add_argument("dlls", nargs="+")
    ap.add_argument("--pages-dir", default=os.path.join("docs", "reference"))
    ap.add_argument("--defs-dir", default=os.path.join("sdk", "def"))
    ap.add_argument("--index", default=None)
    ap.add_argument("--defs-only", action="store_true",
                    help="emit only the .def link surface (for oversized modules); no page, no index row")
    args = ap.parse_args()

    rows = []
    for dll in args.dlls:
        named, ordonly = read_exports(dll)
        classes, c_exp, globs, unres = classify(named)
        stem = os.path.splitext(os.path.basename(dll))[0]
        dec = len(named) - len(c_exp)
        write_def(dll, named, None, os.path.join(args.repo, args.defs_dir), stem)
        if args.defs_only:
            print("wrote .def only: %s  (named=%d ordonly=%d)" % (stem, len(named), ordonly))
            continue
        md, stem, dec, cn, kc = render_page(dll, classes, c_exp, globs, unres, named, ordonly)
        pd = os.path.join(args.repo, args.pages_dir)
        os.makedirs(pd, exist_ok=True)
        page_path = os.path.join(pd, stem + ".md")
        open(page_path, "w", encoding="utf-8", newline="\n").write(md)
        rows.append((stem, len(named), dec, cn, len(globs), ordonly, kc, source_tag(dll)))
        print("wrote %s  (named=%d dec=%d C=%d classes=%d ordonly=%d)"
              % (page_path, len(named), dec, cn, kc, ordonly))

    if args.index:
        ts = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        idx = ["# System interface reference", "",
               '??? warning "Generated file — do not edit by hand"',
               "    Regenerate: `python tools/sdk_surface.py . <dll ...> --index docs/reference/index.md` "
               "(generated %s)." % ts, "",
               "Framework-only SDK surface of the IHU system DLLs — classes, methods, "
               "signatures and ordinals recovered from PE export tables (MSVC "
               "demangling), **no code bodies**. The raw `.def` link surfaces live in "
               "the repo's top-level `sdk/def/` (text; compile `.lib` from them with a "
               "real `lib.exe`/`llvm-lib`). This covers the system core that the "
               "app-facing link set in `SasdallasSensusSDK` does not (see "
               "[sources](../sources.md)).", "",
               "| Module | Source | Named | C++ | C | Classes | Ordinal-only | Reference |",
               "|---|---|---:|---:|---:|---:|---:|---|"]
        for stem, named, dec, cn, gl, ordo, kc, src in sorted(rows):
            idx.append("| `%s` | `%s` | %d | %d | %d | %d | %d | [%s](%s.md) |"
                       % (stem, src, named, dec, cn, kc, ordo, stem, stem))
        open(os.path.join(args.repo, args.index), "w", encoding="utf-8", newline="\n").write(
            "\n".join(idx) + "\n")
        print("wrote index", os.path.join(args.repo, args.index), "(%d modules)" % len(rows))


if __name__ == "__main__":
    main()
