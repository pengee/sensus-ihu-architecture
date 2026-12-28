#!/usr/bin/env python3
"""Extract a file from a FAT32 partition in a raw disk image.
Usage: python fatget.py IMG partition(1-4) path/to/FILE OUT
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fatroots import Fat32, entries

img_path, pnum, want, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
bases = [34816, 1835008, 3145728, 4456448]
img = open(img_path, "rb")
fs = Fat32(img, bases[pnum - 1])
segs = [s for s in want.strip("/").split("/") if s]
cur = entries(fs, 2)
node = None
for seg in segs:
    hit = [(n, d, s, c) for n, d, s, c in cur if n.lower() == seg.lower()]
    if not hit:
        print("missing", seg, "in", [n for n, _, _, _ in cur][:50]); sys.exit(1)
    node = hit[0]
    if node[1]:
        cur = entries(fs, node[3])
name, isdir, size, cl = node
data = fs.rd(cl, cap_bytes=max(size + 1024 * 1024, 16 * 1024 * 1024))[:size]
open(out, "wb").write(data)
print("wrote", out, len(data), "bytes")
