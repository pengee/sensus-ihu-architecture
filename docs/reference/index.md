# System interface reference

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/sdk_surface.py . <dll ...> --index docs/reference/index.md` (generated 2026-12-30T07:12:43Z).

Framework-only SDK surface of the IHU system DLLs — classes, methods, signatures and ordinals recovered from PE export tables (MSVC demangling), **no code bodies**. The raw `.def` link surfaces live in the repo's top-level `sdk/def/` (text; compile `.lib` from them with a real `lib.exe`/`llvm-lib`). This covers the system core that the app-facing link set in `SasdallasSensusSDK` does not (see [sources](../sources.md)).

| Module | Source | Named | C++ | C | Classes | Ordinal-only | Reference |
|---|---|---:|---:|---:|---:|---:|---|
| `AppSettingLib` | `RAMIMAGE/modules` | 2511 | 2511 | 0 | 41 | 0 | [AppSettingLib](AppSettingLib.md) |
| `GraphicsLib` | `RAMIMAGE/modules` | 2374 | 2362 | 12 | 295 | 0 | [GraphicsLib](GraphicsLib.md) |
| `NEventBaseLib` | `RAMIMAGE/modules` | 464 | 464 | 0 | 83 | 0 | [NEventBaseLib](NEventBaseLib.md) |
| `NStandardLib` | `RAMIMAGE/modules` | 1266 | 1266 | 0 | 182 | 0 | [NStandardLib](NStandardLib.md) |
| `PhysicalMemory` | `RAMIMAGE/modules` | 3 | 0 | 3 | 0 | 0 | [PhysicalMemory](PhysicalMemory.md) |
| `SharedMem` | `RAMIMAGE/modules` | 4 | 0 | 4 | 0 | 0 | [SharedMem](SharedMem.md) |
| `cpucom` | `RAMIMAGE/modules` | 5 | 0 | 5 | 0 | 0 | [cpucom](cpucom.md) |
| `iccom_if` | `RAMIMAGE/modules` | 5 | 0 | 5 | 0 | 0 | [iccom_if](iccom_if.md) |
| `shm` | `RAMIMAGE/modules` | 5 | 0 | 5 | 0 | 0 | [shm](shm.md) |
