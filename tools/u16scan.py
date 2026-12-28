#!/usr/bin/env python3
"""Scan a byte range of an image for UTF-16LE printable runs; print offset + string.
Usage: u16scan.py IMG START_SEC END_SEC [MINLEN] [--ascii]
"""
import sys, re

img, s, e = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mn = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4].isdigit() else 6
mode = "u16"
if "--ascii" in sys.argv:
    mode = "ascii"
f = open(img, "rb")
f.seek(s * 512)
CH = 8 * 1024 * 1024
if mode == "u16":
    pat = re.compile(rb"(?:[\x20-\x7e]\x00){%d,}" % mn)
    def dec(b): return b.decode("utf-16-le", "ignore")
else:
    pat = re.compile(rb"[\x20-\x7e]{%d,}" % mn)
    def dec(b): return b.decode("ascii", "ignore")
pos = s * 512
carry = b""
while True:
    blk = f.read(CH)
    if not blk:
        break
    data = carry + blk
    for m in pat.finditer(data):
        st = pos - len(carry) + m.start()
        print("%d\t%s" % (st, dec(m.group()).replace("\n", " ")[:300]))
    carry = data[-64:]
    pos += len(blk)
