#!/usr/bin/env python3
"""Print strings containing a keyword from a binary (ASCII + UTF-16LE), deduped."""
import re, sys

path = sys.argv[1]
kws = [k.lower() for k in sys.argv[2:]] or ["rpm", "fuel"]
data = open(path, "rb").read()

out = []
for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
    out.append((m.start(), m.group().decode("latin1")))
for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
    out.append((m.start(), m.group().decode("utf-16le", "ignore")))

seen = set()
for off, s in out:
    sl = s.lower()
    if any(k in sl for k in kws) and s not in seen:
        seen.add(s)
        print(f"{off:#x}  {s!r}")
