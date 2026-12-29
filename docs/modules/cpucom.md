# Module dossier: `cpucom.dll` (kernel, `CPM1:`)

**Status:** analyzed (surface)
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; exports + strings 2026-12-28 (agent recon, spot-verified).

## Role

The **kernel-side provider of the `CPM1:` device** — RTDS "CpuCom": cross-core mailbox transport + shared-memory plumbing between the M-CPU and the SH core. Registered as `Drivers\BuiltIn\CPUCOM` (`Prefix=CPM`, `Dll=cpucom.dll`, `ISTPriority`, `Index`) — confirmed by plaintext strings inside `files\default.hv` (see the MIKE note below). [analysis]

## Interface (as exported)

Stream-driver surface `CPM_Init / CPM_Open / CPM_Close / CPM_Deinit / CPM_IOControl`; services the ioctls used by user mode ([iccom_if dossier](iccom_if.md)): `SEND(1)`, `RECEIVE(2)`, `MEMALLOC(5)`, `MEMFREE`. [analysis]

## Internals worth knowing

- Imports `CEDDK.dll` (cache maintenance — non-cached/uncached handling of shared buffers).
- Uses `MemoryMappingEx` / `MmMapIoSpace` (maps the SICR + shared SRAM), OALR-sourced SYSINTR IST; helpers `cpucom_lib_PWriteSharedMem / PReadSharedMem / Sicr_int / Pintr` — the SICR is the SH↔R-Car interrupt register. [analysis: symbol strings]
- Init error string **`SH.bin is not loaded. Register value [%#08x]`** → the SH-core firmware blob `SH.bin` must be resident before `CPM_Init`; **no `SH.bin` in the RAMIMAGE files section** — it comes from elsewhere (boot stage / another region — [open question](../open-questions.md), prime lead for SH-core code).

## MIKE note (doctrine update)

`default.hv` carries the `MIKE` magic at offset 8 but its **cell bodies are plaintext strings** (we read `CPUCOM`/`Prefix=CPM`/`Dll=cpucom.dll` directly, verified byte-for-byte 2026-12-28). "Hives are a dead end" is retired → **`Drivers\BuiltIn` is recoverable via string extraction**; a proper cell parser is backlog. [analysis]

## Evidence log

- 2026-12-28 — exports + BuiltIn registration verified; SH.bin finding.
