#!/usr/bin/env python3
r"""Generate docs/modules/import-graph.md — who imports the bus DLLs.

Inputs (local analysis data, never committed):
  A. inventory/inventory.json  — per-bank module tables with `imports` lists
     (produced by tools/inventory.py from the extracted CE7 banks).
  B. fatout/QtVictoriaIF.dll and fatout/IVIExtension.dll — DLLs carved from
     the \SD2\APL FAT partition, parsed here with pefile.

Output:
  docs/modules/import-graph.md — per-target "imported by" lists for RAMIMAGE,
  SWDL-bank presence/importer counts, a compact matrix table, and the full
  imported-DLL lists of the two FAT carves.

Usage:
  python tools/importgraph.py [--inventory PATH] [--fatout DIR] [--out PATH]

Defaults resolve relative to this repo: the sibling ../ihu-dump-analysis/
directory holds the local analysis data. The markdown is generated — edit
this script, not the page. Deterministic: everything sorted case-insensitively.
"""
import argparse
import json
import os
import sys
import time

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUMP_DIR = os.path.join(os.path.dirname(REPO_DIR), "ihu-dump-analysis")

# Fixed display order. NEventWatcher.exe is a process, not a DLL —
# zero importers is expected; it is here as a bus participant.
TARGETS = [
    "IPILib.dll",
    "NEventBaseLib.dll",
    "NStandardLib.dll",
    "SharedMem.dll",
    "shm.dll",
    "iccom_if.dll",
    "UICommonLib.dll",
    "AppSettingLib.dll",
    "EBLib.dll",
    "NEventWatcher.exe",
]

FAT_CARVES = ["QtVictoriaIF.dll", "IVIExtension.dll"]


def key(s):
    return s.lower()


def importers_of(modules, target):
    t = target.lower()
    return sorted((n for n, m in modules.items()
                   if any(str(i).lower() == t for i in m.get("imports", []))),
                  key=key)


def fat_imports(path):
    import pefile
    pe = pefile.PE(path, fast_load=True, max_symbol_exports=0x100000)
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
    names = set()
    for e in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
        d = e.dll
        n = d if isinstance(d, (bytes, bytearray)) else d.name
        names.add((n if isinstance(n, (bytes, bytearray)) else str(n))
                  .decode("latin1"))
    pe.close()
    return sorted(names, key=key)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inventory", default=os.path.join(
        DUMP_DIR, "inventory", "inventory.json"))
    ap.add_argument("--fatout", default=os.path.join(DUMP_DIR, "fatout"))
    ap.add_argument("--out", default=os.path.join(
        REPO_DIR, "docs", "modules", "import-graph.md"))
    a = ap.parse_args()

    with open(a.inventory, encoding="utf-8") as f:
        inv = json.load(f)
    ram = inv["banks"]["RAMIMAGE"]["modules"]
    swdl = inv["banks"]["SWDL"]["modules"]

    rows = {}  # target -> dict(ram_importers, swdl_importers, swdl_present)
    for t in TARGETS:
        rows[t] = {
            "ram_importers": importers_of(ram, t),
            "swdl_importers": importers_of(swdl, t),
            "swdl_present": any(n.lower() == t.lower() for n in swdl),
        }

    carves = {}
    for name in FAT_CARVES:
        p = os.path.join(a.fatout, name)
        carves[name] = fat_imports(p)

    # sanity checks — fail loudly if the data changed under us
    if "appsettinglib.dll" not in [x.lower() for x in carves["QtVictoriaIF.dll"]]:
        sys.exit("SANITY FAIL: QtVictoriaIF.dll does not import AppSettingLib.dll")
    nstd = len(rows["NStandardLib.dll"]["ram_importers"])
    if nstd < 20:
        sys.exit("SANITY FAIL: NStandardLib.dll importer count %d unexpectedly low" % nstd)

    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    md = []
    md.append("# Import graph — bus DLLs")
    md.append("")
    md.append('??? warning "Generated file — do not edit by hand"')
    md.append("    Regenerate: `python tools/importgraph.py` (`generated %s`). " % stamp)
    md.append("    Inputs: local `inventory/inventory.json` + `fatout/` carves (paths via `--inventory` / `--fatout`).")
    md.append("")
    md.append("Evidence base: IHU 3.2 RAMIMAGE module import tables (407 modules) and the two")
    md.append("`\\SD2\\APL` FAT-partition carves (`QtVictoriaIF.dll`, `IVIExtension.dll`, pefile).")
    md.append("Match is case-insensitive on the PE import-directory DLL names; a module that")
    md.append("loads a target only via `LoadLibrary` will **not** appear.")
    md.append("")
    md.append("## Matrix")
    md.append("")
    md.append("| Target | RAMIMAGE importers | SWDL bank | SWDL importers |")
    md.append("|---|---:|---|---:|")
    for t in TARGETS:
        r = rows[t]
        md.append("| `%s` | %d | %s | %d |" % (
            t, len(r["ram_importers"]),
            "present" if r["swdl_present"] else "absent",
            len(r["swdl_importers"])))
    md.append("")
    md.append("## RAMIMAGE importers per target")
    md.append("")
    for t in TARGETS:
        r = rows[t]
        md.append("### `%s`" % t)
        md.append("")
        md.append("imported by: %d modules — %s" % (
            len(r["ram_importers"]),
            ", ".join("`%s`" % n for n in r["ram_importers"]) if r["ram_importers"] else "_none_"))
        md.append("")
        md.append("SWDL bank: %s; imported by %d SWDL modules." % (
            "present" if r["swdl_present"] else "absent", len(r["swdl_importers"])))
        if r["ram_importers"] != r["swdl_importers"]:
            only_ram = sorted(set(r["ram_importers"]) - set(r["swdl_importers"]), key=key)
            only_swdl = sorted(set(r["swdl_importers"]) - set(r["ram_importers"]), key=key)
            if only_ram:
                md.append("  RAMIMAGE-only importers: %s" % ", ".join("`%s`" % n for n in only_ram))
            if only_swdl:
                md.append("  SWDL-only importers: %s" % ", ".join("`%s`" % n for n in only_swdl))
        md.append("")
    md.append("## FAT carves (`\\SD2\\APL`) — how the Qt layer reaches the bus")
    md.append("")
    for name in FAT_CARVES:
        imps = carves[name]
        md.append("### `%s` — %d imported DLLs" % (name, len(imps)))
        md.append("")
        for i in imps:
            tag = " ← bus target" if any(i.lower() == t.lower() for t in TARGETS) else ""
            md.append("- `%s`%s" % (i, tag))
        md.append("")
    md.append("Note: `IVIExtension.dll` reaches the bus only *transitively* through")
    md.append("`QtVictoriaIF.dll`; `QtVictoriaIF.dll` is where the Qt layer touches")
    md.append("`AppSettingLib.dll`, `NEventBaseLib.dll` and the `N*` platform libs directly.")
    md.append("")

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md))
    print("wrote", os.path.abspath(a.out))
    for t in TARGETS:
        print("  %-20s RAMIMAGE importers: %2d | SWDL: %-7s (%2d importers)" % (
            t, len(rows[t]["ram_importers"]),
            "present" if rows[t]["swdl_present"] else "absent",
            len(rows[t]["swdl_importers"])))
    for name in FAT_CARVES:
        print("  %-20s imported DLLs: %d" % (name, len(carves[name])))


if __name__ == "__main__":
    main()
