#!/usr/bin/env python3
"""Generate the machine inventory for the IHU firmware analysis wiki.

Scans the extracted CE7 banks (RAMIMAGE, RAMIMAGE2, SWDL, SWDL2) produced by
extract-regions.py and writes:
  - a JSON inventory (local only; default: <dump>/../inventory/inventory.json)
  - docs/modules/index.md        (module tables per bucket + bank diffs)
  - docs/modules/files-index.md  (OS file-section inventory)

Usage:
  python tools/inventory.py OUT_DIR REPO_DIR [--json PATH]
    OUT_DIR  = the extract-regions output (contains RAMIMAGE/, SWDL/, ...)
    REPO_DIR = the wiki repo (contains docs/)

The markdown is generated — edit tools/inventory.py, not the pages.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time

import pefile

BANKS = ["RAMIMAGE", "RAMIMAGE2", "SWDL", "SWDL2"]

# First match wins. Heuristic triage only — corrected by manual reports.
BUCKETS = [
    (r"(?i)^(vehiclefunction|appsettinglib|ivie|qtvicoria|vfunc)", "vehicle"),
    (r"(?i)^(ipilib|nevent|nproc|shm\.dll|iccom|eventsr|ipc)", "ipc-bus"),
    (r"(?i)^(hmimanager|qtarbiter|uicommon|startup|apploader|qtui|ipcqt|eblib|shellmgr|homescreen)", "app-shell"),
    (r"(?i)^(navi|radio|tuner|dab|player|ipo|ipod|btapp|camera|browser|msg|telephon|telem|dipo|mirrorlink|androidauto|carplay|tts|speech|vr[a-z]|otam|filecleaner)", "builtin-app"),
    (r"(?i)^qt", "qt-runtime"),
    (r"(?i)(^bt[a-z]|btsdp|btapi|btpb|btav|btavrcp|wlan|wifi|802|telem|gprs|ppp$|ras[a-z]?|ws2|sock|netbt|dhcp|dns|tcpip|wsnmp|httpsv|ftpsv|irda|rfcomm|sdp|obex|vcm|most)", "connectivity"),
    (r"(?i)(splitter|decoder|encoder|parser|filter|codec|aac|mp3|wma|flac|vorbis|avi|mpg|mkv|mp4|asf|wmv|divx|dts|imf|strm|wave|dsound|ae[a-z]?lib|audio|sound|sbc|ancp|midi|aud)", "media"),
    (r"(?i)(ddi|rgx|pvr|egl|gles|gx[a-z]|gapi|graphicslib|display|lcd|^mon\.dll|d3d|surface|gpe2d|cam[a-z]*ev|video)", "graphics"),
    (r"(?i)(hid|kbd|touch|mou|input|pen|joystick|remotekey|steering)", "input"),
    (r"(?i)(partmgr|fatfs|exfat|fsdmgr|^storage|nand|flash|atadr|ata[a-z]|scsi|usbmsc|usbdisk|binfs|ramdisk|fsmount|relsdk|blockdev|dm[a-z]?|vhdx|diskcache)", "storage"),
    (r"(?i)(diag|swdl|cesh|wceload|update|csp[a-z]?|servicehistory)", "diag-update"),
    (r"(?i)(crypt|cert|ssl|tls|secur|sch|credssp|nwapi|dpapi|keys|p11)", "security"),
    (r"(?i)^N[A-Z]", "platform-lib"),
    (r"(?i)(coredll|filesys|regapi|loadmgr|device|devmgr|^pm\.dll|pmext|gwnw|windows|commctrl|ole|oledb|sql|odbc|xml|mfc|atl|ayg|^shell|explorer|webdav|inkx|通知)", "os-core"),
]


def bucket_of(name):
    for rx, b in BUCKETS:
        if re.search(rx, name):
            return b
    return "misc"


def sha12(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pe_info(path):
    info = {"imports": [], "exports": [], "export_count": 0, "pe": False}
    try:
        pe = pefile.PE(path, fast_load=True, max_symbol_exports=0x100000)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"],
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
        info["pe"] = True
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            info["imports"] = sorted({m.dll.decode(errors="replace")
                                      for m in pe.DIRECTORY_ENTRY_IMPORT})
        if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
            info["export_count"] = len(pe.DIRECTORY_ENTRY_EXPORT.symbols)
            info["exports"] = [
                (e.name.decode(errors="replace") if e.name
                 else "ord%d" % (e.ordinal or 0))
                for e in pe.DIRECTORY_ENTRY_EXPORT.symbols]
    except Exception:
        pass
    return info


def scan_bank(out_dir, bank):
    mods, files = {}, {}
    mdir = os.path.join(out_dir, bank, "modules")
    fdir = os.path.join(out_dir, bank, "files")
    if os.path.isdir(mdir):
        for n in sorted(os.listdir(mdir)):
            p = os.path.join(mdir, n)
            # Skip non-modules. Opening a module in IDA drops DB sidecars next to the
            # real PE (.id0/.id1/.id2/.nam/.til; .i64 for a saved DB); these are not
            # modules and (when a session is live) can be locked — hash crashes.
            if not os.path.isfile(p) or n.lower().endswith(
                    (".i64", ".id0", ".id1", ".id2", ".nam", ".til", ".idb", ".map")):
                continue
            e = {"size": os.path.getsize(p), "sha256": sha12(p), "bucket": bucket_of(n)}
            e.update(pe_info(p))
            mods[n] = e
    if os.path.isdir(fdir):
        for n in sorted(os.listdir(fdir)):
            p = os.path.join(fdir, n)
            if not os.path.isfile(p):
                continue
            with open(p, "rb") as f:
                magic = f.read(2)
            files[n] = {"size": os.path.getsize(p), "sha256": sha12(p),
                        "magic": "PE" if magic == b"MZ" else "data"}
    return {"modules": mods, "files": files}


def table(rows):
    out = ["| Module | KiB | sha256¹ | Imports | Exps |",
           "|---|---:|---|---:|---:|"]
    for name, e in rows:
        out.append("| `%s` | %s | `%s` | %d | %d |" % (
            name, "{:,.0f}".format(e["size"] / 1024), e["sha256"][:12],
            len(e["imports"]), e["export_count"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir", help="extract-regions OUTDIR")
    ap.add_argument("repo_dir", help="wiki repo root")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    t0 = time.time()
    inv = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "banks": {b: scan_bank(a.out_dir, b) for b in BANKS}}
    json_path = a.json or os.path.join(a.out_dir, "..", "inventory", "inventory.json")
    os.makedirs(os.path.dirname(os.path.abspath(json_path)), exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(inv, f)
    print("wrote", os.path.abspath(json_path), "(local only)")

    md = ["# Module index",
          "",
          "??? warning \"Generated file — do not edit by hand\"",
          '    Regenerate: `python tools/inventory.py <extract-dir> .` '
          "(`generated %s`). Buckets are heuristic triage; reports override." % inv["generated_utc"],
          "",
          "Evidence base: IHU 3.2 full eMMC capture, RAMIMAGE bank A unless noted.",
          "¹ First 12 hex chars of the file's SHA-256 (full hashes in the local JSON inventory).",
          ""]
    ri = inv["banks"]["RAMIMAGE"]["modules"]
    ri2 = inv["banks"]["RAMIMAGE2"]["modules"]
    sd = inv["banks"]["SWDL"]["modules"]
    sd2 = inv["banks"]["SWDL2"]["modules"]

    def diff(a, b):
        return sorted(set(a) - set(b)), sorted(set(b) - set(a))

    dA, dB = diff(ri, ri2)
    dS, dS2 = diff(sd, sd2)
    only_ri = sorted(set(ri) - set(sd))
    md += ["## Bank diffs",
           "",
           "- RAMIMAGE vs RAMIMAGE2 (OTA A/B banks): `%d` only-in-A, `%d` only-in-B%s"
           % (len(dA), len(dB),
              (" — " + ", ".join("`%s`" % x for x in (dA + dB)[:20])) if (dA or dB) else ""),
           "- SWDL vs SWDL2: `%d` only-in-A, `%d` only-in-B" % (len(dS), len(dS2)),
           "- Modules in RAMIMAGE but not in the SWDL recovery bank: `%d`" % len(only_ri),
           "", "## RAMIMAGE — %d modules" % len(ri), ""]

    groups = {}
    for n, e in ri.items():
        groups.setdefault(e["bucket"], []).append((n, e))
    for bucket in sorted(groups, key=lambda b: (-len(groups[b]), b)):
        rows = sorted(groups[bucket])
        md += ["### `%s` — %d" % (bucket, len(rows)), ""] + table(rows) + [""]

    idx = os.path.join(a.repo_dir, "docs", "modules", "index.md")
    os.makedirs(os.path.dirname(idx), exist_ok=True)
    with open(idx, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print("wrote", idx, "(%d modules, %d buckets)" % (len(ri), len(groups)))

    fm = ["# OS file index", "",
          "??? warning \"Generated file — do not edit by hand\"",
          "    Regenerate with `tools/inventory.py`. Files section of the RAMIMAGE CE-ROM.",
          "", "| File | KiB | Type | sha256¹ |", "|---|---:|---|---|"]
    for n, e in sorted(inv["banks"]["RAMIMAGE"]["files"].items()):
        fm.append("| `%s` | %s | %s | `%s` |" % (
            n, "{:,.0f}".format(e["size"] / 1024), e["magic"], e["sha256"][:12]))
    fidx = os.path.join(a.repo_dir, "docs", "modules", "files-index.md")
    with open(fidx, "w", encoding="utf-8") as f:
        f.write("\n".join(fm) + "\n")
    print("wrote", fidx, "(%d files)" % len(inv["banks"]["RAMIMAGE"]["files"]))
    print("done in %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
