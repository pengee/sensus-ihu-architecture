#!/usr/bin/env python3
"""Print the root directory entries of each FAT32 partition (bounded, no recursion).
Also follow a specific directory given as --path a/b/c .
"""
import struct, sys

class Fat32:
    def __init__(self, img, base):
        self.img = img
        img.seek(base * 512); b = img.read(512)
        if b[510:512] != b"\x55\xAA": raise ValueError("no sig")
        self.bps = struct.unpack_from("<H", b, 11)[0]
        self.spc = b[13]
        res = struct.unpack_from("<H", b, 14)[0]
        nfats = b[16]
        fat32sz = struct.unpack_from("<I", b, 36)[0]
        self.csize = self.spc * self.bps
        self.dbase = (base + res + nfats * fat32sz) * 512
        img.seek((base + res) * 512)
        n = min(fat32sz * 512, 256 * 1024 * 1024)
        self.fat = struct.unpack("<%dI" % (n // 4), img.read(n))

    def chain(self, cl, cap=200000):
        out = []
        seen = 0
        while 2 <= cl < 0x0FFFFFF8 and seen < cap:
            out.append(cl); cl = self.fat[cl]; seen += 1
        return out

    def rd(self, cl, cap_bytes=64 * 1024 * 1024):
        data = b""
        for c in self.chain(cl):
            if len(data) >= cap_bytes: break
            self.img.seek(self.dbase + (c - 2) * self.csize)
            data += self.img.read(self.csize)
        return data

def entries(fs, cl):
    data = fs.rd(cl)
    out = []; i = 0; pend = []
    while i + 32 <= len(data):
        e = data[i:i + 32]
        if e[0] == 0: break
        if e[0] == 0xE5: pend = []; i += 32; continue
        attr = e[11]
        if (attr & 0x0F) == 0x0F: pend.append(e); i += 32; continue
        if attr & 0x08: pend = []; i += 32; continue
        lf = [x for x in pend if (x[11] & 0x0F) == 0x0F]
        if lf:
            parts = []
            for x in reversed(lf):
                u = x[1:11] + x[14:26] + x[28:32]
                parts.append(u.decode("utf-16-le", "ignore"))
            name = "".join(parts).split("\x00")[0]
        else:
            name = e[8:16].decode("ascii", "ignore").rstrip() + (
                "." + e[16:19].decode("ascii", "ignore").rstrip() if e[16:19].strip() else "")
        if name not in (".", ".."):
            out.append((name, bool(attr & 0x10),
                        struct.unpack_from("<I", e, 28)[0],
                        (struct.unpack_from("<H", e, 20)[0] << 16) | struct.unpack_from("<H", e, 26)[0]))
        pend = []; i += 32
    return out

def main():
    img_path = sys.argv[1]
    bases = [34816, 1835008, 3145728, 4456448]
    path = None
    if "--path" in sys.argv:
        path = sys.argv[sys.argv.index("--path") + 1].strip("/").lower().split("/")
    img = open(img_path, "rb")
    for bi, base in enumerate(bases, 1):
        try:
            fs = Fat32(img, base)
        except Exception as ex:
            print("p%d: skip (%s)" % (bi, ex)); continue
        try:
            ents = entries(fs, 2)
        except Exception as ex:
            print("p%d: root error %s" % (bi, ex)); continue
        print("== p%d root: %d entries ==" % (bi, len(ents)))
        if path is None:
            for name, d, size, cl in ents:
                print("  %s %10d %s" % ("D" if d else "F", size, name))
        elif bi == int(sys.argv[sys.argv.index("--base") + 1]):
            cur = ents; walked = []
            for seg in path:
                hit = [(n, d, s, c) for n, d, s, c in cur if n.lower().startswith(seg)]
                if not hit:
                    print("path broken at '%s'; current level has: %s" % (seg, [n for n, _, _, _ in cur][:40]))
                    cur = None; break
                n, d, s, c = hit[0]; walked.append(n); cur = entries(fs, c) if d else None
                if cur is None: print("not a dir:", n); break
            if cur is not None:
                print("path /%s ->" % "/".join(walked))
                for name, d, size, cl in cur:
                    print("  %s %10d %s" % ("D" if d else "F", size, name))

if __name__ == "__main__":
    main()
