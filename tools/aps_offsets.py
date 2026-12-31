#!/usr/bin/env python3
"""Generate the APS shared-memory field layout from AppSettingLib.dll accessors.

Every APS_*Getter/Setter/Editor accessor is a small compiled function doing
`value = *(T*)(base + OFFSET)` (or the store form) where OFFSET is a constant,
followed by a DumpData(field-name) trace call. This tool disassembles all
accessor exports with capstone, recovers (offset, access size, direction),
and emits docs/modules/aps-layout.md.

Usage: python tools/aps_offsets.py APPSETTINGLIB_DLL REPO_DIR
IDA-verified anchors (2026-12-28):
  GetFuel@CarConfigGetter        = u8  @ +0xAFA   (`LDRBNE R2,[R3,#0xAFA]`)
  Get/SetTirePressure@UserDataPS = u8  @ +0x10C6  (`ADD R3,R3,#0x1000` +
                                                  `LDRB R2,[R3,#0xC6]`), profile-indexed
The heuristic takes the FIRST plausible field access in each accessor; complex
accessors are skipped and counted. Output is a starting map to refine at runtime.
"""
import os
import re
import sys
import time

import capstone
import pefile

CLS_RE = re.compile(r"\?(?P<m>(?:Get|Set)[A-Za-z0-9_]+)@(?P<cls>APS_[A-Za-z]+)")
IMM_RE = re.compile(r"#(?:0x[0-9a-fA-F]+|\d+)\s*$")
BRACKET_IMM_RE = re.compile(r"\[(?:r\d+|sp|fp), #(?P<imm>0x[0-9a-fA-F]+|\d+)\]\s*$")
BRACKET_RE = re.compile(r"\[(?:r\d+|sp|fp)\]\s*$")
MAX_FIELD = 0x20000  # 128 KiB sane region upper bound


BASE_FETCH_RE = re.compile(r"^ldr\s+(?P<dst>r\d+), \[r\d+, #(?P<off>0x[0-9a-fA-F]+|\d+)\]$")
# Accessors are compiled with conditional field accesses (`LDRBNE R2,[R3,#0xAFA]`),
# so the mnemonic is (ldr|str)(size?)(condition?) — capstone prints them fused.
FIELD_LOAD_RE = re.compile(r"^(?P<mn>(?:ldr|str)(?:sb|sh|b|h|d)?(?:eq|ne|cs|hs|cc|lo|mi|pl|vs|vc|hi|ls|ge|lt|gt|le)?)\s+\w+, \[(?P<base>r\d+), #(?P<imm>0x[0-9a-fA-F]+|\d+)\]$")
FIELD_LOAD_REGBASE = re.compile(r"^(?P<mn>(?:ldr|str)(?:sb|sh|b|h|d)?(?:eq|ne|cs|hs|cc|lo|mi|pl|vs|vc|hi|ls|ge|lt|gt|le)?)\s+\w+, \[(?P<base>r\d+)\]$")
# Accessors are ALSO compiled with conditional high-part adds (`ADDNE R3,R3,#0x11000`
# then `LDRBNE R2,[R3,#lo]`) whenever the null-check folded into conditional
# execution instead of a branch — so this must accept condition/+S suffixes like
# FIELD_LOAD_RE, or the 0x1000-class high part is silently dropped (community issue
# #2 / daifuku-labs 2026-12-29: 254 offsets incl. all 20 radio FrequencySteps).
ADD_FROM_BASE_RE = re.compile(r"^add(?:eq|ne|cs|hs|cc|lo|mi|pl|vs|vc|hi|ls|ge|lt|gt|le|al)?s?\s+(?P<dst>r\d+), (?P<base>r\d+), #(?P<imm>0x[0-9a-fA-F]+|\d+)$")
CCS = ("eq", "ne", "cs", "hs", "cc", "lo", "mi", "pl", "vs", "vc",
       "hi", "ls", "ge", "lt", "gt", "le", "al")
SIZE_BY_SFX = {"": 4, "b": 1, "sb": 1, "h": 2, "sh": 2, "d": 8}


def mem_size(mn):
    """Access width from a (possibly condition-suffixed) ldr/str mnemonic."""
    rest = mn[3:]
    for cc in CCS:
        if rest.endswith(cc):
            rest = rest[:-len(cc)]
            break
    return SIZE_BY_SFX.get(rest)


def analyze(code, va):
    """Return (size, offset) — or ('p', offset) for pointer-returning accessors.

    Precise model: capture the region base via `LDR Rb,[Rthis,#N]` (N<=16),
    then accept only accesses whose address register is Rb — direct
    `[Rb,#imm]` (conditional suffixes like `LDRBNE` included) or via
    `ADD Rp,Rb,#hi` (+ bare/imm load on Rp). `ADD Rb,Rb,#hi` accumulates —
    the compiler splits large offsets (TirePressure: #0x1000 then #0xC6).
    Frame/sp/pc/other-register traffic is ignored by construction.
    """
    if va & 1:
        va -= 1
    insns = []
    for mode in (capstone.CS_MODE_ARM, capstone.CS_MODE_THUMB):
        md = capstone.Cs(capstone.CS_ARCH_ARM, mode)
        got = list(md.disasm(code, va))
        if got and sum(i.size for i in got) >= min(len(code), 16):
            insns = got
            break
    base = None
    accum = 0     # constants added to the base register itself
    pend = None   # (reg, abs-offset-so-far)
    for ins in insns:
        line = (ins.mnemonic + " " + ins.op_str).lower()
        if base is None:
            m = BASE_FETCH_RE.match(line)
            if m and int(m.group("off"), 0) <= 16:
                base = m.group("dst")
            continue
        m = ADD_FROM_BASE_RE.match(line)
        if m and m.group("base") == base:
            hi = int(m.group("imm"), 0)
            if m.group("dst") == base:
                accum += hi
            else:
                # derived pointer, e.g. `ADD r0, base, #hi` (pointer return)
                pend = (m.group("dst"), accum + hi)
            continue
        m = FIELD_LOAD_RE.match(line)
        if m:
            size = mem_size(m.group("mn"))
            if size is None:
                continue
            if m.group("base") == base:
                off = accum + int(m.group("imm"), 0)
                if off < MAX_FIELD:
                    return size, off
            elif pend and m.group("base") == pend[0]:
                off = pend[1] + int(m.group("imm"), 0)
                if off < MAX_FIELD:
                    return size, off
            continue
        m = FIELD_LOAD_REGBASE.match(line)
        if m and pend:
            size = mem_size(m.group("mn"))
            if size is not None and m.group("base") == pend[0] and pend[1] < MAX_FIELD:
                return size, pend[1]
    # pointer-returning getters: last pattern `ADD r0, base, #off` then BX
    for ins in reversed(insns):
        line = (ins.mnemonic + " " + ins.op_str).lower()
        m = ADD_FROM_BASE_RE.match(line)
        if m and m.group("base") == base and m.group("dst") == "r0":
            off = accum + int(m.group("imm"), 0)
            if off < MAX_FIELD:
                return "p", off
    return None


def main():
    dll, repo = sys.argv[1], sys.argv[2]
    pe = pefile.PE(dll, fast_load=True, max_symbol_exports=0x100000)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]])
    data = pe.get_memory_mapped_image()
    ib = pe.OPTIONAL_HEADER.ImageBase
    exps = sorted(((e.name.decode("latin1"), e.address)
                   for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.name),
                  key=lambda x: x[1])
    rows = {}
    parsed = skipped = 0
    for i, (name, rva) in enumerate(exps):
        m = CLS_RE.search(name)
        if not m:
            continue
        thumb = bool(rva & 1)
        rva &= ~1
        end = exps[i + 1][1] & ~1 if i + 1 < len(exps) else rva + 0x200
        code = data[rva:min(end, rva + 0x200)]
        va = ib + rva | (1 if thumb else 0)
        got = analyze(code, va)
        if not got:
            skipped += 1
            continue
        size, off = got
        parsed += 1
        d = "W" if m["m"].startswith("Set") else "R"
        rows.setdefault(m["cls"], []).append((off, size, d, m["m"]))

    out = ["# APS shared-memory field layout",
           "",
           '??? warning "Generated file — do not edit by hand"',
           "    Regenerate: `python tools/aps_offsets.py <AppSettingLib.dll> .` "
           "(generated %s)." % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "",
           "Evidence base: IHU 3.2 `RAMIMAGE/modules/AppSettingLib.dll` — static "
           "capstone recovery of accessor constants (heuristic first-access scan; "
           "%d/%d parsed, %d skipped as complex). Anchors IDA-verified 2026-12-28: "
           "`GetFuel` = `CarConfig`+`0xAFA` (u8), `Get/SetTirePressure` = "
           "`UserDataPersonalSettings`+`0x10C6` (u8, profile-indexed). "
           "2026-12-29: high-part adds are now read in their conditional forms "
           "(`ADDNE`) too, correcting 254 offsets incl. the radio `FrequencyStep` "
           "fields — thanks to community reporter daifuku-labs (issue #2)." % (
               parsed, parsed + skipped, skipped),
           "",
           "**How to use:** offsets index the mapped region payload (after the "
           "4-byte `NProcSharedMemory` size header). `R`/`W` = which direction the "
           "accessor moves data. Treat as a starting map — cross-check against a "
           "live region dump ([runtime procedure](../vehicle-data.md#runtime-test-"
           "procedure-pending-car-trip)); some accessors with computed indexing "
           "(profile arrays) report the base offset.",
           ""]
    for cls in sorted(rows):
        merged = {}
        for off, size, d, m in rows[cls]:
            merged.setdefault((off, size), {"R": [], "W": []})[d].append(m)
        out += ["## `%s` — %d fields" % (cls, len(merged)), ""]
        out += ["| Offset | Size | R/W | Fields |", "|---:|---:|---|---|"]
        for (off, size) in sorted(merged, key=lambda t: (t[0], str(t[1]))):
            rw = "+".join(k for k in ("R", "W") if merged[(off, size)][k])
            names = sorted(set(merged[(off, size)]["R"] + merged[(off, size)]["W"]))
            shown = ", ".join("`%s`" % n for n in names[:4])
            out.append("| `0x%X` | %s | %s | %s |" % (
                off, "ptr" if size == "p" else size, rw,
                shown + (" +…" if len(names) > 4 else "")))
        out.append("")
    p = os.path.join(repo, "docs", "modules", "aps-layout.md")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("wrote", p, "| parsed %d/%d, %d classes" % (parsed, parsed + skipped, len(rows)))
    ok = True
    for cls, off, want in (("APS_SharedMemoryCarConfigGetter", 0xAFA, "GetFuel"),
                           ("APS_SharedMemoryUserDataPersonalSettingsGetter",
                            4294, "GetTirePressure")):
        hit = any(o == off and want in names for (o, _), names in
                  [((x[0], x[1]), x[3]) for x in rows.get(cls, [])])
        print("anchor", want, hex(off), "->", "OK" if hit else "MISS")
        ok = ok and hit
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
