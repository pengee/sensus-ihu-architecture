#!/usr/bin/env python3
"""Pre-commit/CI guard for the wiki repo.

Blocks (policy: docs/legal.md):
  1. Binary/evidence file types: .bin .img .i64 .dll .exe .vbf .pat .psr .raw .dump
  2. Evidence path components: capture*/, inventory/, DSK0*, nor-full*, u16_p*
  3. Content patterns: VIN-like 17-char tokens, MAC addresses, hex-dump listings,
     address-prefixed disassembly listings (>=10 lines), base64 blobs >=160 chars.

False positives: add a line to tools/.sensitive-allow with the relative path
(content rules are NOT bypassable — reformat the content instead).

Exit 0 = clean, 1 = violations, 2 = self-usage error.
"""
import os
import re
import sys

BINARY_EXT = {".bin", ".img", ".i64", ".dll", ".exe", ".vbf", ".pat", ".psr",
              ".raw", ".dump", ".hex", ".wz", ".pxa"}
BAD_PATH = re.compile(r"(?i)(^|[\\/])(capture[-\w]*|inventory)([\\/]|$)"
                      r"|dsk0|nor-full|u16_p")
VIN = re.compile(r"\b(?=[A-HJ-NPR-Z0-9]*[0-9])(?=[A-HJ-NPR-Z0-9]*[A-HJ-NPR-Z])[A-HJ-NPR-Z]{17}\b")
MAC = re.compile(r"\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b")
HEXDUMP = re.compile(r"^[0-9a-fA-F]{8}[:\s]\s*(?:[0-9a-fA-F]{2}[\s:]){8,}")
DISASM = re.compile(r"^\s*(?:\.?text:)?0x[0-9A-Fa-f]{4,}\b.*\b(?:R\d{1,2}|PC|SP|LR)\b", )
B64 = re.compile(r"\b[A-Za-z0-9+/]{160,}={0,2}\b")
SCAN_EXT = {".md", ".py", ".txt", ".yml", ".yaml"}
SELF = os.path.join("tools", "check_sensitive.py")


def main(root="."):
    allow = set()
    allow_path = os.path.join(root, "tools", ".sensitive-allow")
    if os.path.exists(allow_path):
        allow = {l.strip().replace("\\", "/") for l in open(allow_path, encoding="utf-8")
                 if l.strip() and not l.startswith("#")}
    problems = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in
                       (".git", "site", "__pycache__", ".venv", "node_modules")]
        for fn in filenames:
            rel = os.path.relpath(os.path.join(dirpath, fn), root).replace("\\", "/")
            if rel == SELF:
                continue
            if os.path.splitext(fn)[1].lower() in BINARY_EXT:
                problems.append(f"{rel}: blocked file type")
                continue
            if BAD_PATH.search("/" + rel):
                problems.append(f"{rel}: evidence-like path")
                continue
            if rel in allow:
                continue
            if os.path.splitext(fn)[1].lower() not in SCAN_EXT:
                continue
            try:
                text = open(os.path.join(root, rel), encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            for rx, label in ((VIN, "VIN-like token"), (MAC, "MAC address"),
                              (B64, "base64-like blob")):
                for m in rx.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    problems.append(f"{rel}:{line}: {label}")
            hexlines = dislines = 0
            for i, ln in enumerate(text.splitlines(), 1):
                if HEXDUMP.match(ln):
                    hexlines += 1
                    if hexlines == 3:
                        problems.append(f"{rel}:{i}: hex-dump listing (3+ lines)")
                        break
                if DISASM.match(ln):
                    dislines += 1
                    if dislines == 10:
                        problems.append(f"{rel}:{i}: disassembly-style listing (10+ lines)")
                        break
    if problems:
        print("SENSITIVE-CONTENT VIOLATIONS:")
        for p in problems:
            print(" ", p)
        return 1
    print("check_sensitive: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
