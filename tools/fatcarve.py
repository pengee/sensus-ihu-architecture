#!/usr/bin/env python3
"""Carve files from FAT32 partitions in a raw image by locating 8.3 directory entries.
Usage: python fatcarve.py IMG 83NAME[:8.3, uppercase] OUTDIR
"""
import struct, sys, os, mmap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fatroots import Fat32

img_path, sfn, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
bases = [34816, 1835008, 3145728, 4456448]
name83 = sfn.encode()
f = open(img_path, "rb")
mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
os.makedirs(outdir, exist_ok=True)
found = 0
pos = 0
while True:
    i = mm.find(name83, pos)
    if i < 0: break
    ent = mm[i:i + 32]
    if ent[:11] == name83 and not (ent[11] & 0x08):
        size = struct.unpack_from("<I", ent, 28)[0]
        cl = (struct.unpack_from("<H", ent, 20)[0] << 16) | struct.unpack_from("<H", ent, 26)[0]
        for bi, base in enumerate(bases, 1):
            end = bases[bi] * 512 if bi < len(bases) else mm.size()
            if base * 512 <= i < end:
                try:
                    fs = Fat32(f, base)
                    blob = fs.rd(cl)[:size]
                    out = os.path.join(outdir, f"{sfn}_p{bi}_c{cl}.bin")
                    open(out, "wb").write(blob)
                    print("p%d cluster %d size %d attr %02X -> %s (magic %s)" %
                          (bi, cl, size, ent[11], out, blob[:2]))
                    found += 1
                except Exception as ex:
                    print("p%d cluster %d: %s" % (bi, cl, ex))
                break
    pos = i + 1
if not found:
    print("no directory entries found for", sfn)
