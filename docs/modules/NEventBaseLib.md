# Module report: `NEventBaseLib.dll`

**Status:** analyzed
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays + string catalog 2026-12-28. PDB: `C:\SPAIHU\M-CPU\ObjectCE700_ARM (ARMv7)\Release\Lib\NEventBaseLib\NEventBaseLib.pdb`.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/NEventBaseLib.md).

## Role

The **inter-process event bus** of the M-CPU (Nokia-platform heritage): typed event posting/watching plus a simpler point-to-point message channel. Everything at the IPI layer rides on it. [analysis]

## Building blocks (from exports + error strings)

| Class | Role (evidence) |
|---|---|
| `NEventQueue` / `NEventQueueExtInfo` | the shared queue; monitor loops `::Run` with `RegisterProcBit` per subscriber ("NEventQueue::Run - RegisterProcBit failed") |
| `NEventTransmitter` | poster; packs events ("PostEvent PackError"), supports large events via `NLargeSizeEventMemory` (spills big payloads to shared memory) |
| `NEventWatcher` / `NEventBaseReceiver` / `NEventHandler` / `NEventBaseProxy` | subscriber side; `RegisterCurrentProcess()`; handlers keyed by `dwFuncId` |
| `NHandlerBase(name, type)` | named handler, up to 64 WCHARs, with request receiver variant |
| **`NProcMsgForwarder` / `NProcMsgReceiver`** | named **point-to-point message pipes**: `Connect(name)`, `SendMsg(buf,len)` → `NPROC_MSG_RESULT`; `Create(name, …)`, `ReceiveMsg(buf,len)` |
| `NProcessManager` | process registry (register/unregister current process; bitmask source) |
| `NProcFuncStub` | RPC-style stub dispatching ("ParseMsg Error", "Rcv Error") |

All bus storage is `NProcSharedMemory` (imports of its vtable/Open/Alloc visible in-module [analysis]) → i.e. named WEC7 mappings again — see [NStandardLib report](NStandardLib.md).

## Data-flow edges

- **In:** `IPILib.dll` (typed layer, 12 imports incl. `NProcMsgForwarder/Receiver`, `NProcSharedMemory`), app services.
- **Out:** coredll (events/mappings), `NStandardLib` (sync + mappings).

## Key strings of interest

- `'NEventTransmitter: LargeEv AllocError'`, `'NEventQueueExtInfo::Run - RegisterProcBit failed'`, `'NProcFuncStub::ParseMsg Error'`, `'ProcSanity Err: '` (full set in local scan).

## Open questions

1. On-wire layout of `NEventQueue` records (header, funcId encoding) — next deep pass or via NEventWatcher dump.
2. Live queue/channel names per domain (runtime; names are caller parameters, no static strings found [analysis]).
3. `NProcSanityChecker` watchdog behavior.

## Evidence log

- 2026-12-28 — export + string reconstruction; message-forwarder API surface proven; wire layout deferred.
