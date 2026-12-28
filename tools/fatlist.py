#!/usr/bin/env python3
"""List files in a FAT32 partition of the IHU eMMC image (read-only).
Usage: fatlist.py DSK0.img START_SEC [--find SUBSTR] [--dump CLUSTERSIZE_BYTES OUTFILE --cl CL --size N]
"""
import struct, sys

class Fat32:
    def __init__(self, img, base):
        self.img = img; self.base = base
        img.seek(base * 512); b = img.read(512)
        if b[510:512] != b"\x55\xAA":
            raise ValueError("no boot signature")
        self.bps = struct.unpack_from("<H", b, 11)[0]
        self.spc = b[13]
        res = struct.unpack_from("<H", b, 14)[0]
        nfats = b[16]
        fat32sz = struct.unpack_from("<I", b, 36)[0]
        if self.bps != 512 or self.spc == 0:
            raise ValueError("bps=%d spc=%d" % (self.bps, self.spc))
        self.csize = self.spc * self.bps
        self.rootsec = res + nfats * fat32sz
        self.dbase = (base + self.rootsec) * 512
        img.seek((base + res) * 512)
        n = fat32sz * 512 // 4
        self.fat = struct.unpack("<%dI" % n, img.read(n * 4))

    def chain(self, cl):
        out = []
        while 2 <= cl < 0x0FFFFFF8 and len(out) < 8 * 1024 * 1024:
            out.append(cl)
            cl = self.fat[cl]
        return out

    def rd(self, cl, ln=None):
        pos = 0; data = b""
        for c in self.chain(cl):
            self.img.seek(self.dbase + (c - 2) * self.csize)
            blk = self.img.read(self.csize)
            if pos >= len(blk):
                pos -= len(blk); continue
            take = self.csize - pos
            if ln is not None:
                take = min(take, ln - len(data))
            data += blk[pos:pos + take]; pos = 0
            if ln is not None and len(data) >= ln:
                break
        return data

def lfn_name(entries):
    parts = []
    for e in entries:
        u = e[1:11] + e[14:26] + e[28:32]
        parts.append(u.decode("utf-16-le", "ignore"))
    return "".join(reversed(parts)).split("\x00")[0]

def walk(fs, dircl, path, out, depth=0):
    if depth > 12 or not dircl:
        return
    data = fs.rd(dircl)
    i = 0; pend = []
    while i + 32 <= len(data):
        e = data[i:i + 32]
        if e[0] == 0:
            break
        if e[0] == 0xE5:
            pend = []; i += 32; continue
        attr = e[11]
        if (attr & 0x0F) == 0x0F:
            pend.append(e); i += 32; continue
        pend_lfn = [x for x in pend if (x[11] & 0x0F) == 0x0F]
        if attr & 0x08:  # volume label
            pend = []; i += 32; continue
        base = e[8:16].decode("ascii", "ignore").rstrip()
        ext = e[16:19].decode("ascii", "ignore").rstrip()
        name = lfn_name(pend_lfn) if pend_lfn else (base + ("." + ext if ext else ""))
        cl = (struct.unpack_from("<H", e, 20)[0] << 16) | struct.unpack_from("<H", e, 26)[0]
        size = struct.unpack_from("<I", e, 28)[0]
        isdir = bool(attr & 0x10)
        if name not in (".", ".."):
            out.append((path + "/" + name, isdir, size, cl))
            if isdir:
                walk(fs, cl, path + "/" + name, out, depth + 1)
        pend = []
        i += 32

def main():
    img_path, base = sys.argv[1], int(sys.argv[2])
    find = None; dump_cl = None; dump_sz = None; dump_out = None
    args = sys.argv[3:]; i = 0
    while i < len(args):
        if args[i] == "--find": find = args[i + 1].lower(); i += 2
        elif args[i] == "--cl": dump_cl = int(args[i + 1]); i += 2
        elif args[i] == "--size": dump_sz = int(args[i + 1]); i += 2
        elif args[i] == "--out": dump_out = args[i + 1]; i += 2
        else: i += 1
    img = open(img_path, "rb")
    fs = Fat32(img, base)
    if dump_cl is not None:
        data = fs.rd(dump_cl, dump_sz)
        open(dump_out, "wb").write(data)
        print("dumped", dump_out, len(data)); return
    out = []
    walk(fs, 2, "", out)
    print("entries:", len(out))
    for name, isdir, size, cl in out:
        if find and find not in name.lower(): continue
        print("%s %10d c%-8d %s" % ("D" if isdir else "F", size, cl, name))

main()
