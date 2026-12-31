#!/usr/bin/env python3
"""Dump PE exports + imported DLL names for one or more files."""
import sys, pefile

for path in sys.argv[1:]:
    print("=" * 20, path.split("\\")[-1].split("/")[-1])
    try:
        pe = pefile.PE(path, fast_load=True, max_symbol_exports=0x100000)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_EXPORT'],
            pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
        if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
            for e in pe.DIRECTORY_ENTRY_EXPORT.symbols:
                name = e.name.decode() if e.name else f"ord{e.ordinal}"
                print(f"  EXP {name} @ {hex(e.address) if e.address else '?'}")
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            for m in pe.DIRECTORY_ENTRY_IMPORT:
                print(f"  IMP {m.dll.decode()} ({len(m.imports)} funcs)")
                if "--importnames" in sys.argv:
                    for i in m.imports:
                        nm = (i.name.decode() if i.name else f"ord{i.ordinal}")
                        print(f"      {nm}")
    except Exception as ex:
        print("  ERROR:", ex)
