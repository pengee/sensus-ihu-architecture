# Module report: `shm.dll`

**Status:** analyzed
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☐
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays 2026-12-28.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/shm.md).

## Role

**SH-core health monitor + recorder**, exposed as a stream device (`Drivers\BuiltIn\SHM`, `Prefix=SHM` → device `\SHM1:` synthesized by devmgr — the literal string does not appear in ROM). It maps SH-core-side register regions (VSP, IMR, TMU, SCIFB1, Audio-DMAC, SSI, SH4A blocks — `shmMapMemory` family) to watch audio-chain health (ANC/FG/UART/SSI), and maintains the `RecArea*` record ring; log component `DRV_SHM` (`DRV_SHM.LOG`, per `logdef.dll`). Composes `SharedMem.dll` (CPUCOM alloc/translate) + `iccom_if.dll` (fatal-error watch/terminate) + a monitor thread. Debug tag `[SHM][Error]`. [analysis: strings + decompile; registration from `default.hv` plaintext cells]

Consequence: the `RecArea*` ring is an **audio/SH-core health log**, not a generic vehicle-signal buffer — the "candidate raw-CAN mailbox" hypothesis is now pointed at `CPM1:` internals and `SH.bin` instead (see [cpucom](cpucom.md)).

## Interface (as exported)

| Export | Purpose |
|---|---|
| `SHM_Init(paramPath)` | reads registry config (below) → starts `shMonitorStart` thread → returns instance context |
| `SHM_Open` / `SHM_Close` | per-app session on the instance |
| `SHM_IOControl` | stream-dispatch to region operations |
| `SHM_Deinit` | teardown |

## Registry contract (`shmGetRegParams`) [analysis]

`HKLM\<paramPath>` (path passed by the calling app) → value **`Key`** (string) = path of the real config subkey, whose **`Prefix`** must equal **`SHM`**; recognized tuning values (defaults in code):

| Value | Default | Purpose (as named) |
|---|---|---|
| `ShmThreadPriority` | 145 | monitor thread priority |
| `ExecLogChkCycle` | 2000 ms | execution-log check cycle |
| `ExecLogPrintCycle` | 6000 ms | execution-log print cycle |
| `RecInfoChkCycle` | — | recording enable |
| `AncRecThreadPriority` | 144 | recording thread priority |
| **`RecAreaPhysAddr`** | — | **physical base of the recording ring** |
| `RecDataEntryNum` / `RecDataEntrySize` / `RecCycle` | — | ring geometry |

Registration + tuning values are readable directly from plaintext cells of `default.hv` (`Drivers\BuiltIn\SHM`) — extractor is backlog OQ6e; no runtime needed for the table itself [analysis].

## Data-flow edges

- **In:** **no static ROM importers** [analysis: import graph] — consumers reach it via `LoadLibrary`/device route (candidates in `\SD2\APL`; runtime trace needed, tracked in backlog).
- **Out:** `SharedMem.dll` (`rtds_memory_drv_app_init/cleanup`, `system_memory_app_rt_change_apaddr`), `iccom_if.dll` (`iccom_drv_app_watch_fatal_error/terminate_fatal_error`), `CPM1:`.

## Notes

- The `RecArea*` ring is likely where the SH core writes periodic records (candidate location for raw/gatewayed vehicle frames — connect to the RPM-claim discussion in [Vehicle Data Plane](../vehicle-data.md#rpm-claim); needs runtime mapping to confirm).

## Evidence log

- 2026-12-28 — Hex-Rays: init/registry/monitor path proven; imports confirm RTDS composition.
