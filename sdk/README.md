# `sdk/` — system interface surface (SDK Tier 1)

Framework-only link/reference surface for the IHU 3.2 system DLLs, generated
from the PE export tables of the captured ROM image. **Names, signatures and
ordinals only — no code bodies** (see the wiki's [legal
posture](../docs/legal.md)). This is a docs-site companion, not a compiler SDK.

## What's here

- `def/<Module>.def` — MS `LIBRARY`/`EXPORTS` definition files with the
  decorated (mangled) export names, verbatim from each binary. These are the
  source of truth for linking: a `.def` drives `lib.exe`/`llvm-lib` to produce
  an import library, or a `dumpbin /exports`-equivalent on the device DLL.
  Oversized modules (e.g. `NDeviceLib`, 8192 named + 1257 ordinal-only) are
  emitted **here only** (def, no wiki page).

The human-readable class/method reference (demangled, grouped, collapsible) is
rendered as wiki pages under [`docs/reference/`](../docs/reference/index.md);
this folder holds the machine-readable halves.

## Why "system" DLLs specifically

The app-facing link set — Qt5.*, IVIExtension, QtVictoriaIF, the SPA/QML
runtime — is already covered by the community `SasdallasSensusSDK` repo. This
surface targets the **system core** that set does *not* cover (APS, the NEvent/
IPC bus, the device bus, graphics, the shared-memory/physical-RAM primitives),
so the two are complementary rather than duplicative.

## Regenerating

```
python tools/sdk_surface.py . <path-to-DLL> [<path-to-DLL> ...] \
    --pages-dir docs/reference --defs-dir sdk/def --index docs/reference/index.md
```

`--defs-only` emits just the `.def` (for oversized modules). Signatures come
from Windows `dbghelp!UndecorateSymbolNameW` (via `ctypes`) — MSVC encodes the
full prototype (access, class, args, return, `const`) in the decorated name, so
no disassembly is involved. Regenerate from the same capture to reproduce; the
committed pages match the generators byte-for-byte.

## Building import libraries

`.def` → `.lib` needs a real WinCE/ARM library manager
(`lib.exe`/`llvm-lib` with an ARM target). This box's `C:\WINCE700` `lib.exe` is
*not* that tool (it is coreutils `link`), so import libs are deliberately **not**
committed here — build them in a machine with a working SDK, or reuse the
`SasdallasSensusSDK` CMake toolchain pointed at these `.def`s.

## Current coverage

- **Link kit:** 268 first-party `.def`s (every RAMIMAGE OEM DLL with named
  exports), emitted by `tools/sdk_sweep.py` over the ROM module bank with a
  conservative third-party/stock-CE exclusion. Compiled `.lib` still not
  committed (needs a real ARM librarian — see above).
- **Machine-truth overview:** `docs/reference/system-overview.md` lists the
  export surface of **all 407** ROM modules (named / C++ / C / ordinal-only /
  class count / top classes), doubling as the accuracy ground-truth table for
  the module reports.
- **Full interface pages** (collapsible class/method breakdown) for a curated
  9: AppSettingLib, NEventBaseLib, NStandardLib, GraphicsLib, shm, SharedMem,
  PhysicalMemory, iccom_if, cpucom. `NDeviceLib` and the other large modules are
  def + overview row only.

Scope is the **ROM system image**; APL binaries (Diag.exe, CommManager.exe,
QtVictoriaIF/IVIExtension, …) are app-space and live in the `fatout/apl` carve —
not part of this system link kit. Extend the curated page set or re-sweep by
re-running `tools/sdk_sweep.py`.
