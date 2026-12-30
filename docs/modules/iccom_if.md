# Module report: `iccom_if.dll`

**Status:** deep
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☐ / FAT `\SD2\APL` ☐
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays study 2026-12-28. Full IDA database stays local.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/iccom_if.md).

## Role

User-mode bridge to **RTDS ICCom** (Renesas R-Car *Inter-Core Communication*) — the request/reply message channel between the M-CPU (WEC7, this OS) and the **SH core**. Debug tags in strings: `[iccom_if]`, `[iccom_drv]`. [analysis]

## Interface (as exported)

| Export | Purpose |
|---|---|
| `iccom_drv_app_new` | open endpoint → opens kernel device **`CPM1:`** (`CreateFileW`, rw) |
| `iccom_drv_app_delete` | close endpoint handle |
| `iccom_drv_app_send_message` | marshals a 32-byte request struct and calls internal `send_command` |
| `iccom_drv_app_watch_fatal_error` | registers cross-core fatal-error notification |
| `iccom_drv_app_terminate_fatal_error` | triggers/acknowledges fatal-error teardown |

Kernel `CPM1:` ioctls observed (raw codes): [analysis]

| Code | Name (from debug strings) | Semantics |
|---|---|---|
| 1 | `IOCTL_CPUCOM_SEND` | send message; in-buffer 0x24 B: `{dst word, args, sender procId (GetKData(8)), payload ptr/len (len ≤ 0x7E4 = 2020 B), reply ptr/len}` |
| 2 | `IOCTL_CPUCOM_RECEIVE` | fetch reply; in 0x24 B → out 0x18 B |
| 5 | `IOCTL_CPUCOM_MEMALLOC` | shared-memory allocation `{size, physaddr}` (both page-aligned) — used by `SharedMem.dll`, see its report |

## Named touchpoints

- Device: **`CPM1:`** (the CPUCOM/RTDS kernel driver).
- Reply correlation: named auto-reset event **`EVENT_NAME_<procId>`** (procId via `GetKData(8)`, decimal string; built by `iccom_drv_create_event_name`).
- Sync model: `SEND` → `WaitForSingleObject(event, 10000 ms)` → `RECEIVE` — synchronous request/reply with 10 s timeout. [analysis]

## Data-flow edges

- **In:** `shm.dll` (fatal-error watch/terminate), platform services speaking to SH core.
- **Out:** `CPM1:` kernel driver → ICCom mailboxes → SH core.
- Payloads are opaque to this layer — message ID catalog lives on the SH-core side [open].

## Key strings of interest

- `[iccom_if] %s[%d]: Invalid parameter.` / `Failed to CPM driver open[%#08x].` / `Failed to IOCTL_CPUCOM_SEND|RECEIVE[%#08x].` / `Failed to WaitForSingleObject[%#08x].`

## Open questions

1. ICCom message-ID space — **M-CPU-side half resolved 2026-12-30**: the bus plane is a compiled-in registry ([NSystemInfoLib](NSystemInfoLib.md) — 124 routed event ids, process bits, handler ids) and the sub-CPU messages share event id 80 with a per-message header dword ([framing](NDeviceLib.md#sub-cpu-message-framing-2026-12-30)). Remaining: the SH-core side (VCPU→SH decode tables, 4-hex community-table ids) and the header-id↔handler-class join in consumers — SH-core firmware and runtime work.
2. Which processes call `iccom_drv_app_*` directly vs. via `shm.dll` (import graph shows `shm.dll`; extend to FAT apps at runtime).
3. Kernel driver behind `CPM1:` — its module name (registry hive is MIKE-encrypted, so needs a runtime device map).

## Evidence log (dated, append-only)

- 2026-12-28 — full Hex-Rays pass on all 6 exports + internals; device/ioctl/event scheme proven.

- 2026-12-30 — OQ 1 re-scoped by the registry pass: M-CPU bus plane decoded statically; remaining half is SH-core-side + per-message header-id semantics.
