# Module report: `cpucom.dll` (kernel, `CPM1:`)

**Status:** analyzed (surface)
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; exports + strings 2026-12-28 (agent recon, spot-verified).

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/cpucom.md).

## Role

The **kernel-side provider of the `CPM1:` device** — RTDS "CpuCom": cross-core mailbox transport + shared-memory plumbing between the M-CPU and the SH core. Registered as `Drivers\BuiltIn\CPUCOM` (`Prefix=CPM`, `Dll=cpucom.dll`, `ISTPriority`, `Index`) — confirmed by plaintext strings inside `files\default.hv` (see the MIKE note below). [analysis]

## Interface (as exported)

Stream-driver surface `CPM_Init / CPM_Open / CPM_Close / CPM_Deinit / CPM_IOControl`; services the ioctls used by user mode ([iccom_if report](iccom_if.md)): `SEND(1)`, `RECEIVE(2)`, `MEMALLOC(5)`, `MEMFREE`. [analysis]

## Internals worth knowing

- Imports `CEDDK.dll` (cache maintenance — non-cached/uncached handling of shared buffers).
- Uses `MemoryMappingEx` / `MmMapIoSpace` (maps the SICR + shared SRAM), OALR-sourced SYSINTR IST; helpers `cpucom_lib_PWriteSharedMem / PReadSharedMem / Sicr_int / Pintr` — the SICR is the SH↔R-Car interrupt register. [analysis: symbol strings]
- Init error string **`SH.bin is not loaded. Register value [%#08x]`**. **UPDATE 2026-12-29 (deep hunt): the gate is a hardware register, not a file.** `CPM_Init` (RVA `0x3440`) does `MmMapIoSpace(phys 0xFFEF0040, 4)` and requires the read value **`0xE8080000`**; on mismatch it prints that value. The driver imports *only* `COREDLL` (42 ordinals) + `CEDDK` — **it never opens a file named SH.bin** (the only such string in the module is the error text); the SH-4 image is staged into the SH core by the pre-kernel loader, and this driver merely verifies the handshake — whose magic (`0xE808…`) visibly mirrors the SH-side base `0x80080000`. **The SH-4 firmware is in the eMMC dump**: two A/B image banks at byte offsets `0x166000000`/`0x167000000` (SH-4 **little-endian**, base `0x80080000`, `RT_001 · Dec 21 2018` banner; verified by capstone decode + LE header pointer table; community reports identical offsets on their car). Exhaustive scan (full 6.4 GiB eMMC, all FAT dirs incl. 8.3 names, NOR + harvest copies, UTF-16): **no file named SH.BIN exists anywhere** — the two `SH.BIN` string hits are an ANC log banner (`"%s:%d: SH.BIN Build date and time…"`, `RTFM_SH4A_RCH200/src/anc/`). Activation: `Drivers\Active\87 CPM1:` → `\Drivers\RSMLD\ClientDrivers\Class\CPUCOM` with values `Key`, `Prefix=CPM`, `ISTPriority` — none names SH.bin. Residual: loader stage that programs the register + image header spec (backlog). [analysis: decompile + exhaustive scan]

## MIKE note (doctrine update)

`default.hv` carries the `MIKE` magic at offset 8 but its **cell bodies are plaintext strings** (we read `CPUCOM`/`Prefix=CPM`/`Dll=cpucom.dll` directly, verified byte-for-byte 2026-12-28). "Hives are a dead end" is retired → **the hives are fully parseable**: `tools/hive_strings.py` structural walk published as the [driver registry](driver-registry.md) (`CPUCOM` entry: `RSMLD\ClientDrivers\Class\CPUCOM`, `Prefix=CPM`, `Index=1`, `ISTPriority=130`). [analysis]

## Evidence log

- 2026-12-28 — exports + BuiltIn registration verified; SH.bin finding.
