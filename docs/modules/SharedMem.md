# Module report: `SharedMem.dll`

**Status:** analyzed
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☐
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays 2026-12-28.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/SharedMem.md).

## Role

Thin user-mode wrapper over the **RTDS memory driver** (`CPM1:`) — allocates physical memory regions shared with the SH core and translates pointers inside them. Debug tag `[rtds]`/`[system_memory]` — RTDS = Renesas Real-Time Development Suite, the R-Car multicore framework. [analysis]

## Interface (as exported)

| Export | Purpose |
|---|---|
| `rtds_memory_drv_app_init(size, physaddr)` | both args must be 4 KiB-aligned; `CreateFileW("CPM1:")` + `DeviceIoControl(code 5, IOCTL_CPUCOM_MEMALLOC, in={size,physaddr})`; returns a 16-byte app context `{id, size, …, handle}`; failures logged `Failed to CPM driver open` / `Failed to IOCTL_CPUCOM_MEMALLOC` |
| `rtds_memory_drv_app_cleanup` | closes handle, frees context |
| `system_memory_app_rt_change_physaddr` | pure pointer arithmetic: given `{base, physBase, size}` context + a VA inside the mapped region → returns corresponding **physical** address (VA − mappingBase + physBase) — used when handing addresses to the SH core |
| `system_memory_app_rt_change_apaddr` | inverse translation |

## Data-flow edges

- **In:** `shm.dll` (its only observed RAMIMAGE importer [analysis: import table]).
- **Out:** `CPM1:` kernel driver.

## Notes

- The pairing with `iccom_if.dll` (same kernel device, different ioctl families) proves the RTDS split: **memory** channel vs **message** channel, both under CpuCom.
- Physical addresses of live regions are runtime values (hence the SHM recording config `RecAreaPhysAddr` in shm.dll) — recoverable at runtime, not in ROM [open].

## Evidence log

- 2026-12-28 — Hex-Rays pass on all 4 exports; CPUCOM memalloc + translation semantics proven.
