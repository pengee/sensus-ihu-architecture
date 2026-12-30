# Module report: `NStandardLib.dll` (focus: `NProcSharedMemory`)

**Status:** analyzed (focused pass)
**Buckets:** platform-lib — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays 2026-12-28. PDB path string: `C:\SPAIHU\M-CPU\ObjectCE700_ARM (ARMv7)\Release\Lib\...` [analysis].

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/NStandardLib.md).

## Role

The Volvo/Nokia-line platform C++ foundation used by nearly everything (top importer count in the ROM). Contains process-shared primitives: `NProcSharedMemory`, `NProcSyncObject`, `NProcWaitObject`, `NSyncObject`, error/log helpers.

## `NProcSharedMemory` semantics (proven) [analysis]

| Method | Mechanism |
|---|---|
| `Open(name)` | `CreateFileMappingW(INVALID_HANDLE_VALUE, NULL, PAGE_READWRITE, 0x100, name)` (open-or-fail semantics via `ERROR_ALREADY_EXISTS` check) + `MapViewOfFile` — **plain WEC7 named page-file mapping; NO security attributes** |
| `Alloc(name, size)` | create mapping, write a 4-byte **size header** at offset 0, return pointer **after** the header; region accounting in globals `total_sharedmem_count/size` |
| `CAlloc` | zero-filled variant |
| `Close/Free` | unmap + close |

Consequences [analysis]:

- Any process that knows the **name** can `Open()` any region — WEC7 named mappings are global; the "no ACL on shared memory" claim is now *proven*, not inferred.
- A region's usable layout = `[u32 size][payload…]`.
- `Open()` serializes map/unmap behind a library-local mutex.

## `NProcMsg*` message queue layer (2026-12-30)

The queue machinery behind the NEvent bus lives here, not in NEventBaseLib (which re-exports these classes as jump thunks): `NProcMsgForwarder`/`NProcMsgReceiver` over `NProcMsgQueue` rings in `NProcSharedMemory`, with `NProcSyncObject` (mutex) + `NProcWaitObject`/plain events for signalling — in the msg-bus context named `NMSG_SYNC_%s` / `NMSG_WAIT_%s` / `NMSG_MEM_%s` by the caller name (upper-cased process name on the bus). Notification uses the WEC7-specific `EventModify(handle, 3)`. Full record/cursor layout, result-code table and the funcId envelope: [NEventBaseLib § Wire structures](NEventBaseLib.md#wire-structures) [analysis].


## Data-flow edges

- **In:** AppSettingLib (APS regions), IPILib/NEventBaseLib (bus storage), effectively most app DLLs (see [import graph](import-graph.md)).
- **Out:** coredll (`CreateFileMappingW`, `MapViewOfFile`, …).

## Open questions

1. Enumerate live region names at runtime (documented names so far: `APS_SharedMemMemory*` family — see [Vehicle Data Plane](../vehicle-data.md)).
2. `NProcSyncObject`/`NProcWaitObject` details — **settled for the msg-bus context 2026-12-30** (named mutex/event, names supplied by callers: `NMSG_SYNC_%s`/`NMSG_WAIT_%s`); generic usage elsewhere unchanged.

## Evidence log

- 2026-12-28 — `Alloc`/`Open` decompiled; WEC7 mapping mechanism + size header + no-ACL proven.

- 2026-12-30 — `NProcMsgQueue::AddMsg/GetMsg/IsEmpty` + `NProcMsgForwarder::Connect/SendMsg` + `NProcMsgReceiver::ReceiveMsg` + `NProcFuncStub::Initialize` decompiled: ring framing, header layout, named trio, `EventModify(h,3)` notify, result codes → [NEventBaseLib § Wire structures](NEventBaseLib.md#wire-structures).
