#!/usr/bin/env python3
"""Sweep a bank's module directory: machine-truth export overview for EVERY
module (accuracy ground truth) + a first-party .def link kit.

Reuses tools/sdk_surface.py for export reading + MSVC demangling. The OVERVIEW
lists all modules; DEFS are emitted for modules with named exports unless they
match the exclusion regex (stock Windows CE / third-party OSS that a dev gets
from the real SDK or SasdallasSensusSDK, not from us).

NOTE: every pefile.PE() call in tools/ passes max_symbol_exports=0x100000 -- pefile's default
8192 cap SILENTLY truncates large export tables (names past the cap resurface as ordinal-only;
issue #3 / 2026-12-31). Keep the kwarg when adding new readers.

Usage:
  python tools/sdk_sweep.py REPO MODULES_DIR \
      --overview docs/reference/system-overview.md \
      --defs-dir sdk/def \
      --exclude REGEX \
      --inventory ihu-dump-analysis/inventory/inventory.json

The exclusion list is intentionally conservative (bias to include); the overview
page is the source of truth for what each module actually is.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sdk_surface as S  # noqa: E402

SIDECAR = (".i64", ".id0", ".id1", ".id2", ".nam", ".til", ".idb", ".map")


def load_inventory(path):
    if not path or not os.path.exists(path):
        return {}
    d = json.load(open(path, encoding="utf-8"))
    mods = d.get("banks", {}).get("RAMIMAGE", {}).get("modules", {})
    return {n: (e.get("bucket", "?"), e.get("export_count")) for n, e in mods.items()}


def top_classes(classes, k=4):
    ordered = sorted(classes.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))
    return [c for c, _ in ordered[:k]]


def render_overview(rows, ts):
    head = ["# System exports overview — all ROM modules", "",
            '??? warning "Generated file — do not edit by hand"',
            "    Regenerate: `python tools/sdk_sweep.py . ihu-dump-analysis/out/RAMIMAGE/modules "
            "--overview docs/reference/system-overview.md --defs-dir sdk/def` (generated %s)." % ts,
            "",
            "Machine-truth export surface of every RAMIMAGE module, enumerated from the PE "
            "export directory (names only, MSVC-demangled for class counting; **no code**). "
            "This is the accuracy ground-truth table for the module reports, and the index of "
            "what the `sdk/def/` link kit covers. Columns: **named** = "
            "exports with a name; **C++** = MSVC-decorated; **C** = undecorated; **ord** = "
            "ordinal-only (unnamed); **cls** = distinct demangled classes; **inv** = the "
            "count in `inventory.py` (a ✗ mismatch is a flag, usually a counting difference).",
            "",
            "| Module | Bucket | Named | C++ | C | Ord | Cls | Inv | Top classes |",
            "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    out = list(head)
    for r in rows:
        flag = "" if r["inv"] is None or r["inv"] == r["named"] + r["ordonly"] else " ✗"
        tops = ", ".join("`%s`" % c for c in r["tops"]) if r["tops"] else "—"
        out.append("| `%s` | %s | %d | %d | %d | %d | %d | %s%s | %s |"
                   % (r["stem"], r["bucket"], r["named"], r["dec"], r["cn"],
                      r["ordonly"], r["kc"], r["inv"] if r["inv"] is not None else "?",
                      flag, tops))
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("mods_dir")
    ap.add_argument("--overview", default=None)
    ap.add_argument("--defs-dir", default=os.path.join("sdk", "def"))
    ap.add_argument("--exclude", default="(?!)")
    ap.add_argument("--inventory", default=None)
    args = ap.parse_args()

    inv = load_inventory(args.inventory)
    excl = re.compile(args.exclude, re.I)
    names = sorted(n for n in os.listdir(args.mods_dir)
                   if n.lower().endswith((".dll", ".exe")) and not n.lower().endswith(SIDECAR))

    rows, kept, skipped_excl, skipped_noname = [], 0, 0, 0
    for n in names:
        stem = os.path.splitext(n)[0]
        p = os.path.join(args.mods_dir, n)
        try:
            named, ordonly = S.read_exports(p)
        except Exception as e:  # non-PE / unreadable
            print("  ! skip %s: %s" % (n, e)); continue
        classes, c_exp, globs, unres = S.classify(named)
        dec = len(named) - len(c_exp)
        bucket, inv_n = inv.get(n, ("?", None))
        rows.append(dict(stem=stem, bucket=bucket, named=len(named), dec=dec,
                         cn=len(c_exp), ordonly=ordonly, kc=len(classes),
                         inv=inv_n, tops=top_classes(classes)))
        if not named:
            skipped_noname += 1
            continue
        if excl.search(stem):
            skipped_excl += 1
            continue
        if not n.lower().endswith(".dll"):
            continue  # exes are not link targets — overview only
        S.write_def(p, named, ordonly, os.path.join(args.repo, args.defs_dir), stem)
        kept += 1

    print("modules scanned: %d | defs written: %d | excluded: %d | no-named-exports: %d"
          % (len(names), kept, skipped_excl, skipped_noname))
    mismatches = [r for r in rows if r["inv"] is not None and r["inv"] != r["named"] + r["ordonly"]]
    print("inv-vs-sweep mismatches: %d" % len(mismatches))
    for r in mismatches[:20]:
        print("   %s: inv=%s sweep=%d(named %d+ord %d)"
              % (r["stem"], r["inv"], r["named"] + r["ordonly"], r["named"], r["ordonly"]))

    if args.overview:
        import datetime as _dt
        ts = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        op = os.path.join(args.repo, args.overview)
        os.makedirs(os.path.dirname(op), exist_ok=True)
        open(op, "w", encoding="utf-8", newline="\n").write(render_overview(rows, ts))
        print("wrote overview", op, "(%d rows)" % len(rows))


if __name__ == "__main__":
    main()
