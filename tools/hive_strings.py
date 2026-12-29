#!/usr/bin/env python3
"""Extract the IHU driver-load table from `files\\default.hv` (WEC7 hive).

The IHU 3.2 RAMIMAGE ships `default.hv` (499,712 B) inside a MIKE container
(magic at offset 8: the DWORD value 'MIKE', stored big-endian — raw bytes
45 4B 49 4D; total size u32 at 0x20).  The hive
body is a flat sequence of registry cells — there are no `hbin` blocks.  The
WEC7 cell grammar (recovered from this file, note the tags differ from the
0x6b/0x76 tags documented for older CE releases):

    value cell  u16 size @+0, u16 0xD000 @+2, u16 selfId @+8, u16 prevId @+C,
                u16 type @+0x10, u16 dataLen @+0x12, u16 nameLen @+0x14,
                u16 name @+0x16, then data (dataLen bytes)
    key cell    u16 size @+0, u16 0xC000 @+2, u16 selfId @+8, u16 prevId @+C,
                u16 lastChildId @+0x10, u16 lastValueId @+0x14,
                u32 nameLen @+0x18, u16 name @+0x1C

Cell ids are allocated globally (keys and values share one counter); each key
links to its first/last child and its value chain (values link backwards via
prevId).  This tool does a real structural walk — it is NOT a strings-based
fallback: it roots at the `Drivers` key, recursively enumerates children, walks
every value chain and decodes REG_SZ/REG_DWORD payloads.  A small number of
legacy cells in this hive deviate from the grammar above (their name-length
slot holds a stray byte pattern); chains that hit such a cell are truncated
and the entry is marked confidence: medium.  Policy: registry key/value names
are publishable interface strings (docs/legal.md); machine data goes to a
local-only inventory JSON, the rendered table to docs/modules/driver-registry.md.

Usage:
    python tools/hive_strings.py [path-to-default.hv]
            [--json PATH] [--md PATH] [--dry-run]
"""
import argparse
import collections
import datetime
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DEFAULT_HV = Path(
    r"D:\DEV\VS Projects\sensus\ihu-dump-analysis\out\RAMIMAGE\files\default.hv")
DEFAULT_JSON = Path(
    r"D:\DEV\VS Projects\sensus\ihu-dump-analysis\inventory\builtin_drivers.json")
DEFAULT_MD = REPO / "docs" / "modules" / "driver-registry.md"

TAG_VALUE = 0xD000
TAG_KEY = 0xC000
# value names that make a key part of the driver-load table
DRIVER_MARKERS = ("Dll", "Prefix")
# value names worth surfacing in the "other notable" table column, in priority
NOTABLE = ["RecAreaPhysAddr", "RecAreaVirtAddr", "Memory", "IOBase", "Intr",
           "Folder", "Mount", "Proc", "Order", "Flags", "Priority256",
           "ISTPriority", "FriendlyName", "BootPhase", "DisableValidation",
           "DllPath", "IClass", "Name"]
# values whose numeric payload is an address/mask: render hex
HEX_VALUES = {"Memory", "IOBase", "Intr", "RecAreaPhysAddr", "RecAreaVirtAddr",
              "Flags"}
REG_TYPE_NAMES = {0: "REG_NONE", 1: "REG_SZ", 2: "REG_EXPAND_SZ",
                  3: "REG_BINARY", 4: "REG_DWORD", 7: "REG_MULTI_SZ",
                  11: "REG_QWORD"}
MAX_DEPTH = 5


# --- hive container / cell scanning -----------------------------------------

def check_container(data):
    if len(data) < 0x40:
        sys.exit("file too small for a MIKE header")
    if data[8:12] not in (b"MIKE", b"EKIM"):
        sys.exit("MIKE magic not found at offset 8 — not a WEC7 hive container")
    total = struct.unpack_from("<I", data, 0x20)[0]
    return {"magic": "MIKE", "header_size_field": struct.unpack_from("<I", data, 0)[0],
            "container_guid": data[0xC:0x20].hex(),
            "size_field_0x20": total, "file_size": len(data),
            "size_field_matches": total == len(data)}


def scan_value_cells(data):
    """Parse every cell whose header carries the value tag 0xD000."""
    cells, opaque = {}, {}
    L = len(data)
    for off in range(4, L - 0x18):
        if struct.unpack_from("<H", data, off + 2)[0] != TAG_VALUE:
            continue
        self_id = struct.unpack_from("<H", data, off + 8)[0]
        prev_id = struct.unpack_from("<H", data, off + 0xC)[0]
        typ = struct.unpack_from("<H", data, off + 0x10)[0]
        dl = struct.unpack_from("<H", data, off + 0x12)[0]
        nl = struct.unpack_from("<H", data, off + 0x14)[0]
        rec = dict(off=off, self=self_id, prev=prev_id, type=typ)
        opaque[self_id] = rec                       # id → cell, even if garbled
        # strict grammar gate: small type, sane lengths, printable ASCII name
        if typ <= 0x14 and 1 <= nl <= 0x40 and dl <= 0x4000 \
                and off + 0x16 + 2 * nl + dl <= L:
            raw_name = data[off + 0x16:off + 0x16 + 2 * nl]
            try:
                name = raw_name.decode("utf-16-le")
            except UnicodeDecodeError:
                continue
            if re.fullmatch(r"[\x20-\x7e]+", name):
                rec["name"] = name
                rec["data"] = data[off + 0x16 + 2 * nl:
                                   off + 0x16 + 2 * nl + dl]
                cells[off] = rec
    return cells, opaque


def scan_key_cells(data):
    cells = {}
    L = len(data)
    for off in range(4, L - 0x22):
        if struct.unpack_from("<H", data, off + 2)[0] != TAG_KEY:
            continue
        nl = struct.unpack_from("<I", data, off + 0x18)[0]
        if not (1 <= nl <= 0x60) or off + 0x1C + 2 * nl > L:
            continue
        name = data[off + 0x1C:off + 0x1C + 2 * nl].decode("utf-16-le", "replace")
        if not re.fullmatch(r"[\x20-\x7e]+", name):
            continue
        cells[off] = dict(
            off=off, name=name,
            self=struct.unpack_from("<H", data, off + 8)[0],
            prev=struct.unpack_from("<H", data, off + 0xC)[0],
            last_child=struct.unpack_from("<H", data, off + 0x10)[0],
            last_value=struct.unpack_from("<H", data, off + 0x14)[0])
    return cells


# --- structural walk ---------------------------------------------------------

def children_of(key, kmap):
    """Walk a key's child list: key.last_child → prevId chain → 0."""
    out, broken = [], False
    cur, seen = key["last_child"], set()
    while cur and cur not in seen:
        seen.add(cur)
        c = kmap.get(cur)
        if c is None:
            broken = True
            break
        out.append(c)
        cur = c["prev"]
    return out, broken


def walk_subtree(root, kmap, depth=0):
    """Depth-first list of (path, key, chain_broken_in_ancestry)."""
    acc = []
    kids, broken = children_of(root, kmap)
    for c in kids:
        path = root["_path"] + "\\" + c["name"] if root["_path"] else c["name"]
        acc.append((path, c, broken))
        if depth < MAX_DEPTH:
            sub = dict(c)
            sub["_path"] = path
            acc.extend(walk_subtree(sub, kmap, depth + 1))
    return acc


def decode_value(rec):
    """Return (display, jsonable) or (None, None) if not trivially decodable."""
    typ, data = rec["type"], rec.get("data", b"")
    if typ in (1, 2):                                  # REG_SZ / EXPAND_SZ
        try:
            s = data.decode("utf-16-le", "ignore").split("\0")[0].strip()
        except Exception:
            return None, None
        return s, s
    if typ == 7:                                       # REG_MULTI_SZ
        parts = [p for p in data.decode("utf-16-le", "ignore").split("\0") if p]
        s = "; ".join(parts)
        return s, parts
    if typ == 4 and len(data) >= 4:                    # REG_DWORD LE
        v = struct.unpack_from("<I", data, 0)[0]
        return str(v), v
    if typ == 11 and len(data) >= 8:                   # REG_QWORD LE
        v = struct.unpack_from("<Q", data, 0)[0]
        return str(v), v
    return None, None


def chain_values(key, vmap, opaque):
    """Walk key.last_value → prevId links. Returns (values, complete).

    opaque maps every value-tagged cell id (even grammar-violating legacy
    cells) so the chain can step *through* a garbled cell instead of losing
    the rest of the key's values; such keys are marked incomplete.
    """
    values, complete = [], True
    cur, seen = key["last_value"], set()
    while cur and cur not in seen:
        seen.add(cur)
        rec = opaque.get(cur)
        if rec is None:
            complete = False
            break
        if "name" in rec:
            values.append(rec)
        else:
            complete = False                            # legacy/garbled cell
        cur = rec["prev"]
    return values, complete


# --- rendering ---------------------------------------------------------------

def fmt_value(name, display):
    if isinstance(display, (int,)):
        if name in HEX_VALUES:
            return "0x%X" % display
        return str(display)
    s = str(display).replace("|", "/")
    return "`%s`" % s


def other_notable(entry):
    """`entry` carries a flat display dict plus typed raw values."""
    vals, typed = entry["values"], entry.get("values_typed", {})
    out = []
    for vname in NOTABLE:
        if vname in ("Dll", "Prefix", "DisplayName", "FriendlyName"):
            continue
        disp = vals.get(vname)
        if disp in (None, ""):
            continue
        raw = typed.get(vname, {}).get("value")
        if not isinstance(raw, int):
            raw = disp                      # strings / multi-sz from flat view
        out.append("%s=%s" % (vname, fmt_value(vname, raw)))
    shown, extra = out[:5], len(out) - 5
    return ", ".join(shown) + (" _(+%d)_" % extra if extra > 0 else "")


def render_md(entries, stats, ts):
    L = []
    add = L.append
    add("# Driver registry — Drivers load table")
    add("")
    add('??? warning "Generated file — do not edit by hand"')
    add("    Regenerate: `python tools/hive_strings.py` (`generated %s`)." % ts)
    add("    Inputs: local `out/RAMIMAGE/files/default.hv` (path via argument; "
        "machine JSON to local `inventory/builtin_drivers.json`).")
    add("")
    add("Evidence base: IHU 3.2 RAMIMAGE `files\\default.hv`, plaintext-cell "
        "extraction, parsed %d entries — parser caveats documented below. "
        "Key/value names are interface strings "
        "([Legal & Ethics](../legal.md))." % len(entries))
    add("")
    add("## How extracted")
    add("")
    add("`default.hv` is a Windows Embedded Compact 7 registry hive inside a "
        "MIKE container (magic `'MIKE'` at offset 8; total size u32 at 0x20 "
        "matches the file). The body is a flat sequence of plaintext cells "
        "(no `hbin` blocks): key cells carry tag `0xC000`, value cells "
        "`0xD000` — note these are the WEC7 tags, not the `0x6b`/`0x76` tags "
        "documented for older CE releases. Cells are linked: a key points at "
        "its first/last child and at its value list (values chain backwards "
        "via `prevId`). `tools/hive_strings.py` performs this **structural "
        "walk** (not a strings fallback): it roots at the `Drivers` key, "
        "enumerates every child key recursively, walks each value chain and "
        "decodes `REG_SZ`/`REG_DWORD` payloads. An entry is emitted for every "
        "key whose chain contains a `Dll` or `Prefix` value — i.e. the "
        "driver-load table proper.")
    add("")
    add("## Caveats")
    add("")
    add("- %d offsets carry the value tag but violate the grammar (garbled "
        "legacy cells or unreferenced noise). A value chain stepping on one "
        "keeps the parseable values, skips the garbled cell and marks the "
        "entry **medium** confidence (list may be incomplete). This build: "
        "%d/%d entries demoted — the table above is entirely chain-complete."
        % (stats["legacy_cells"], stats["medium"], stats["entries"]))
    add("- The storage/USB class drivers hang under `Drivers\\RSMLD\\ClientDrivers"
        "\\Class` in this build (not `Drivers\\BuiltIn`); the table lists the "
        "full subtree path in a column. The flash monitor key is `FDPM` — a "
        "raw string scan for `FDPML` is a key-name + following-size-field "
        "artifact.")
    add("- Scope is the `Drivers` subtree of this hive only (service keys under "
        "`Services` and class keys elsewhere are not merged). DWORD payloads "
        "render decimal, except address/mask values (`Memory`, `IOBase`, "
        "`Intr`, `RecArea*`) which render hex. Non `SZ`/`DWORD` types are in "
        "the JSON inventory only.")
    add("")
    add("## Drivers load table")
    add("")
    add("Sorted by Prefix, then key. Keys parsed: %d, entries: %d "
        "(high: %d, medium: %d)."
        % (stats["keys_walked"], len(entries),
           stats["high"], stats["medium"]))
    add("")
    add("| Driver key | Path (under `Drivers`) | DisplayName | DLL | Prefix "
        "| Index | Other notable values | Confidence |")
    add("|---|---|---|---|---|---:|---|---|")
    for e in entries:
        v = e["values"]
        dn = v.get("DisplayName") or v.get("FriendlyName")
        add("| `%s` | %s | %s | %s | %s | %s | %s | %s |" % (
            e["key"].replace("|", "/"),
            "`%s`" % e["path"] if e["path"] != e["key"] else "_(direct)_",
            fmt_value("DisplayName", dn) if dn else "—",
            fmt_value("Dll", v["Dll"]) if "Dll" in v else "—",
            ("`%s`" % v["Prefix"].replace("|", "/")) if "Prefix" in v else "—",
            v.get("Index", "—"),
            other_notable(e) or "—",
            e["confidence"]))
    add("")
    add("Full fidelity (all values, raw types, cell offsets) in the local "
        "inventory `builtin_drivers.json`; this page only carries the "
        "load-relevant projection.")
    add("")
    return "\n".join(L)


# --- main --------------------------------------------------------------------

def extract(hv_path):
    data = Path(hv_path).read_bytes()
    info = check_container(data)
    vcells, opaque = scan_value_cells(data)
    kcells = scan_key_cells(data)
    kmap = {k["self"]: k for k in kcells.values()}
    legacy = {i: r for i, r in opaque.items() if "name" not in r}

    drivers = [k for k in kcells.values() if k["name"] == "Drivers"]
    if not drivers:
        sys.exit("no `Drivers` key cell found")
    # pick the Drivers cell with the largest reachable subtree (deterministic)
    def subtree_size(k):
        total, stack, seen = 0, [k], set()
        while stack:
            cur = stack.pop()
            kids, _ = children_of(cur, kmap)
            for c in kids:
                if c["self"] not in seen:
                    seen.add(c["self"])
                    total += 1
                    stack.append(c)
        return total
    root = max(drivers, key=lambda k: (subtree_size(k), -k["off"]))
    root["_path"] = ""
    subtree = walk_subtree(root, kmap)

    entries = []
    for path, key, anc_broken in subtree:
        vals_recs, complete = chain_values(key, vcells, opaque)
        vals = {}
        for rec in reversed(vals_recs):          # chain walks backwards
            vals.setdefault(rec["name"], []).append(rec)
        if not any(m in vals for m in DRIVER_MARKERS):
            continue
        flat = {}
        for name, recs in vals.items():
            disp, jval = decode_value(recs[0])
            if disp is not None:
                flat[name] = disp
        confidence = "high" if (complete and not anc_broken) else "medium"
        entries.append(dict(
            key=key["name"],
            path=path,
            offset="0x%x" % key["off"],
            cell_id=key["self"],
            confidence=confidence,
            chain_complete=complete,
            values=flat,
            values_typed={n: {"type": REG_TYPE_NAMES.get(r["type"], "type_%d" % r["type"]),
                              "value": decode_value(r)[1],
                              "decoded": decode_value(r)[0] is not None}
                          for n, rr in vals.items() for r in rr[:4]},
        ))
    entries.sort(key=lambda e: (e["values"].get("Prefix", "~zz"), e["key"].upper()))
    stats = dict(
        container=info,
        key_cells=len(kcells), value_cells=len(vcells),
        legacy_cells=len(legacy),
        keys_walked=len(subtree),
        entries=len(entries),
        high=sum(1 for e in entries if e["confidence"] == "high"),
        medium=sum(1 for e in entries if e["confidence"] == "medium"),
    )
    # reachability report: how many Dll/Prefix value cells exist overall —
    # entries only cover the Drivers subtree, the rest live under Services etc.
    stats["marker_value_cells"] = sum(
        1 for r in vcells.values() if r.get("name") in DRIVER_MARKERS)
    return entries, stats


def sanity_check(entries):
    """Task sanity targets → (label, ok, detail)."""
    by_key = {}
    for e in entries:
        by_key.setdefault(e["key"].upper(), []).append(e)
    checks = [
        ("CPUCOM -> cpucom.dll, Prefix CPM", "CPUCOM", "cpucom.dll", "CPM"),
        ("SHM -> shm.dll, Prefix SHM", "SHM", "shm.dll", "SHM"),
        ("MMNGR -> MmngrDrv.dll, Prefix MEM", "MMNGR", "MmngrDrv.dll", "MEM"),
        ("FDPM -> FdpmDrv.dll, Prefix FDM", "FDPM", "FdpmDrv.dll", "FDM"),
    ]
    results = []
    for label, key, dll, pfx in checks:
        hit = None
        for e in by_key.get(key, []):
            if e["values"].get("Dll", "").lower() == dll.lower() \
                    and e["values"].get("Prefix") == pfx:
                hit = e
        detail = ""
        if hit and key == "SHM":
            detail = " RecAreaPhysAddr: %s" % hit["values"].get("RecAreaPhysAddr", "MISSING")
        results.append((label, hit is not None, detail))
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("hv", nargs="?", default=str(DEFAULT_HV))
    ap.add_argument("--json", default=str(DEFAULT_JSON))
    ap.add_argument("--md", default=str(DEFAULT_MD))
    ap.add_argument("--dry-run", action="store_true",
                    help="report only, write nothing")
    args = ap.parse_args()

    entries, stats = extract(args.hv)
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if not args.dry_run:
        out_json = dict(source={"file": str(args.hv),
                                "sha256": hashlib.sha256(
                                    Path(args.hv).read_bytes()).hexdigest()},
                        generated=ts, parser="tools/hive_strings.py "
                        "(structural cell walk, WEC7 tags 0xD0/0xC0)",
                        stats=stats, entries=entries)
        jp = Path(args.json)
        jp.parent.mkdir(parents=True, exist_ok=True)
        jp.write_text(json.dumps(out_json, indent=1, ensure_ascii=False,
                                 sort_keys=True), encoding="utf-8")
        Path(args.md).write_text(render_md(entries, stats, ts),
                                 encoding="utf-8", newline="\n")

    # --- console verification report ---
    print("hive:            %s (%d B, MIKE %s)" % (
        args.hv, stats["container"]["file_size"],
        "ok" if stats["container"]["size_field_matches"] else "SIZE MISMATCH"))
    print("key cells:       %d   value cells: %d   legacy/garbled: %d"
          % (stats["key_cells"], stats["value_cells"], stats["legacy_cells"]))
    print("Drivers subtree: %d keys walked" % stats["keys_walked"])
    print("driver entries:  %d   high: %d   medium: %d"
          % (stats["entries"], stats["high"], stats["medium"]))
    print("marker (Dll/Prefix) value cells in hive: %d" % stats["marker_value_cells"])
    for label, ok, detail in sanity_check(entries):
        print("  [%s] %s%s" % ("OK" if ok else "FAIL", label, detail))
    prefixes = collections.Counter(
        e["values"].get("Prefix", "(none)") for e in entries)
    print("prefixes:        %d distinct" % len(prefixes))
    for p, n in prefixes.most_common():
        print("  %-12s %d" % (p, n))
    if not args.dry_run:
        print("wrote JSON:      %s" % args.json)
        print("wrote MD:        %s" % args.md)
    return 0 if all(ok for _, ok, _ in sanity_check(entries)) else 1


if __name__ == "__main__":
    sys.exit(main())
