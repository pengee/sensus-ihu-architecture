# Module dossier: `MmngrDrv.dll` (kernel, `MEM0:`)

**Status:** analyzed (surface)
**Buckets:** storage/graphics plumbing — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; exports + strings 2026-12-28 (agent recon, spot-verified).

## Role

Kernel provider of **`MEM0:`** — a shared-memory **allocator + IPMMU manager** (R-Car's IOMMU). This is the second CpuCom-adjacent lane: where `CPM1:` moves messages, `MEM0:` hands out and maps the buffers. Registered as `Drivers\BuiltIn\MMNGR` ("MemoryManagerDriver", `Prefix=MEM`) in `default.hv` strings. [analysis]

## Interface (as exported)

`MEM_Init/Open/Close/Deinit/IOControl` + stream ops `MEM_Read/Seek/Write` + power `MEM_PowerUp/PowerDown`.

## Internals worth knowing

- IPMMU management: `SetIpmmu/UnSetIpmmu`, `KernelIoControl(IOCTL_HAL_VL_ADD/REMOVE_TRANSLATION)`, `MXSAAR0/MXSAAR1` register handling, `VAMemBase/HAMemBase/PAMemBaseU/L` logging. [analysis: strings]
- Family: user-mode `MmngrIF.dll` (+ kernel `k.MmngrIF.dll`, both in RAMIMAGE) exports/imports `mmngr_alloc_in_user` / `mmngr_free_in_user`; consumers include `FdpmDrv.dll` (FDPM buffer manager, registered as `Drivers\FDPM`, `Prefix=FDM` → `FdpmIF.dll` user side — key name corrected 2026-12-28 via [driver registry](driver-registry.md); the old "FDPML" was a raw-string artifact) and `libomxr_utility` (OMX layer — the video codecs' buffer path). [analysis: import scan]

## Why it matters here

- Completes the RTDS picture: **messages = CPM1:, buffers = MEM0:, both interrupt-driven via SICR**.
- The OMX/FDPM buffer lane is the hook anyone doing custom video/audio would reuse (see also [Media & Graphics](../media-graphics.md)).

## Evidence log

- 2026-12-28 — exports + BuiltIn registration + IPMMU strings verified.
