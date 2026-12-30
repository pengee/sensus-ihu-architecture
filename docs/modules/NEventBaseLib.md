# Module report: `NEventBaseLib.dll`

**Status:** analyzed (wire-format deep pass 2026-12-30: record layout, carrier ring and funcId space proven from both endpoints)
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays + string catalog 2026-12-28. PDB: `C:\SPAIHU\M-CPU\ObjectCE700_ARM (ARMv7)\Release\Lib\NEventBaseLib\NEventBaseLib.pdb`.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/NEventBaseLib.md).

## Role

The **inter-process event bus** of the M-CPU (Nokia-platform heritage): typed event posting/watching plus a simpler point-to-point message channel. Everything at the IPI layer rides on it. [analysis]

## Building blocks (from exports + error strings)

| Class | Role (evidence) |
|---|---|
| `NEventQueue` / `NEventQueueExtInfo` | the per-destination channel objects **inside `NEventTransmitter`** (internal classes — no exports, hence absent from the export list; proven by RTTI `.?AVNEventQueue@@`/`.?AVNEventQueueExtInfo@@` + trace strings in the module image). The default variant embeds `NSyncObject` + `NProcWaitObject` + **`NProcFuncProxy`**; the *ExtInfo* variant is a leaner twin selected for processes flagged in the event-table's "ext info" slots. The `::Run - RegisterProcBit failed` strings pin the monitor loop + subscriber-bit registration here |
| `NEventTransmitter` | poster; packs events ("PostEvent PackError"), supports large events via `NLargeSizeEventMemory` (spills big payloads to shared memory) |
| `NEventWatcher` / `NEventBaseReceiver` / `NEventHandler` / `NEventBaseProxy` | subscriber side; `RegisterCurrentProcess()`; handlers keyed by `dwFuncId` |
| `NHandlerBase(name, type)` | named handler, up to 64 WCHARs, with request receiver variant |
| **`NProcMsgForwarder` / `NProcMsgReceiver`** | named **point-to-point message pipes**: `Connect(name)` + `SendMsg(buf,len,queueIdx)`, `Create(name,…)` + `ReceiveMsg(buf,len,…)` → `NPROC_MSG_RESULT`. **Implemented in [NStandardLib](NStandardLib.md)** — this DLL merely re-exports them as 16-byte jump thunks (the pattern that first revealed the layering); `NProcFuncStub`/`NProcFuncProxy` (RPC envelope over the pipes) are implemented **here** |
| `NProcessManager` | process registry (register/unregister current process; bitmask source) |
| `NProcFuncStub` | RPC-style stub dispatching ("ParseMsg Error", "Rcv Error") — **the bus server**: `Initialize` creates the named receiver with `maxData+5` sizing; `NEventWatcher::Start` upper-cases the caller name before handing it in |

All bus storage is `NProcSharedMemory` (imports of its vtable/Open/Alloc visible in-module [analysis]) → i.e. named WEC7 mappings again — see [NStandardLib report](NStandardLib.md).

## Wire structures

2026-12-30 deep IDA pass (`NEventBaseLib.dll` + `NStandardLib.dll`) — the record layout the earlier passes deferred. Two layers: typed **event records** (this DLL) carried over **`NProcMsgQueue` rings** (NStandardLib) inside an RPC envelope (`NProcFuncStub`/`NFuncProxy`). Sender (`NEventTransmitter::PostEvent`) and receiver (`NEventWatcher::OnFuncCallReq`) decompile identically — the layout is proven from both endpoints [analysis].

### The event object

`NEvent` base is 16 bytes (derived classes extend it — the 28-byte `NLargeSizeEvent` below):

| Off | Field | Evidence |
|---|---|---|
| +0 | vtable | virtuals used on the bus: `GetEventType` (+12), `GetPackedSize` (+20), `Pack(buf, max, &written)` (+24) |
| +4 | id slot | written by the `NEvent(int, u32)` ctor |
| +8 | timestamp | set to `GetTickCount()` at post time |
| +12 | event type id | this is the wire `eventId` |

### Send path and routing

1. `GetSequenceNo()` — singleton-local counter under `inst_sync`; also used as the large-event shared-memory key.
2. **Routing policy is compiled in.** `NEventTbl::event_tbl` (exported *data* of `NSystemInfoLib.dll`) is indexed by event type; entry stride 8, proven from use: `u32 default-destination procBit` + two policy bytes (`[4]`, `[5]`; only `[5]` reaches the wire). A caller-passed `procId` is mapped via `GetProcBitByProcId`; `GetProcBit(name)`/`GetProcName` resolve the name↔bit registry from the same table family (`proc_tbl`).
3. The event packs **once** into a 1032-byte staging buffer: `[u32 eventId][u32 dstOrPolicy][packed payload…]`, payload cap **1024** (`Pack` called with max=1024; the same `0x408` cap is `NProcFuncStub::SetMaxDataSize` on the receiving stub). Message-buffer total: table id 2 of `NEventBaseLibInfo`, default 10240.
4. **Fan-out** = bit iteration over the destination procBit: per-destination channel array (each `SetSlot(i)`-assigned at construction), the shared staging record handed to the channel's post virtual (vtable +32).
5. **payload > 1024 → large event**: the bytes spill to a named mapping `NLARGE_SIZE_EVENT_MEM_%d` (`%d` = the sequence number) and only a reference is posted: ring `eventId = -1`, payload = 3×u32 `[packedSize][originalEventId][shmKey]`. The watcher opens the map by key, posts the real event from it, then `DeleteLargeSizeEvent` frees it — one map per event, receiver-acknowledged. Failure strings: `NEventTransmitter: LargeEv AllocError`.

### The carrier ring (`NProcMsgQueue` — in NStandardLib)

Each process's stub owns a bus named by the trio below (`%s` = **upper-cased** stub/process name — `NEventWatcher::Start` upper-cases before `SetName`), all over `NProcSharedMemory` (so every region starts behind the 4-byte `Alloc` size header):

| Object | Format | Role |
|---|---|---|
| shared memory | `NMSG_MEM_%s` | bus header + N ring queues |
| mutex | `NMSG_SYNC_%s` | held around every `AddMsg`/`GetMsg` |
| event | `NMSG_WAIT_%s` | post notification via **`EventModify(h, 3)`** (WEC7-specific API) |

Shared header (after the size header): `u16 queueCount` @+0, `u16 stride` @+2 (bytes per queue header — bus-configurable), then queue *i*'s shared control record at `+16 + i·stride`: `+8` = ring capacity, `+12` = **read cursor**, `+16` = **write cursor**, `+20` = absolute VA of the ring buffer (a raw VA works because the named mapping lands identically in every process). Each process keeps a local 20-byte control block per queue double-indirecting into that header.

**Record framing** (`AddMsg`/`GetMsg`): a message occupies `[1 spare byte][u32 LE length][length bytes]`; cursors advance by `length + 4`; **empty ⇔ read cursor == write cursor**; records crossing the ring end are split into two `memcpy` segments; `len+4 > capacity` rejected. The receiver scans queues 0..N-1 and waits with `MsgWaitForMultipleObjectsEx` while pumping window messages (0x9000 = timer, 18 = quit) — the ring service is thread-message-driven. `SendMsg(buf,len,queueIdx)` clamps an out-of-range index to `queueCount-1`.

`NPROC_MSG_RESULT`: `0` ok · `1` interrupted/aborted · `2` wait error or quit · `3` timeout · `4` receive buffer too small / wrap collision · `5` not connected · `6` message too large / ring no room [analysis: all return sites].

### funcId space

`NProcFuncStub` (receiver) / `NProcFuncProxy` (sender — channel name format `CLS_FUNC_PROXY_%X_%X_MEM`) add funcId + caller procId + optional out-buffer to a transfer; the receive virtual is `OnFuncCallReq(srcProcId, funcId, inBuf, inLen, outBuf, outLen)`. The *event* bus uses funcId 0; the transmitter-side receiver `NEventBaseReceiver` handles the control plane [analysis]:

| funcId | Meaning |
|---|---|
| 0 | **event delivery** (record layout above); special eventIds: `-1` large-event reference, `-2` sanity/heartbeat (`NProcSanityEvent` → the sanity slot) |
| 1 | RegisterSanityCheck(callerProcId, u16 timeout) |
| 2 | SanityReplied(callerProcId) |
| 3 | QuitProcess(callerProcId) + unregister sanity |
| 4 | NotifyProcessAbend(procId, payload) — peer-death notification |

funcId 0 at the *transmitter-side* receiver is instead a large-event **delete** request (u32 key at payload+0). Watcher-side dispatch: the record's `u32[1]` indexes the watcher's handler-proxy table (`RegisterHandlerProxy(proxy, slot)`); the staging buffer initially carries the event-table policy byte `[5]` in that word and each channel was `SetSlot`-assigned at construction — the rewrite to the destination's own slot happens inside the channel post method, whose vtable sits in a page that is zeroed in the RAMIMAGE copy, so **slot-stamping is inferred from both endpoints, not directly decompiled**.

### Homebrew and security implications

- **No per-message identity.** Knowing the upper-cased process name is the entire access control: `Connect` to post into a peer's bus — and symmetrically, `Open(NMSG_MEM_<NAME>)` + `ReceiveMsg` consumes messages *destined for that peer*. This concretizes [Security §process-level access](../security.md): the bus is name-or-nothing, no checks above it (same verdict DIMManager's ingress analysis reached for its edge, [DIMManager](DIMManager.md)).
- A homebrew subscriber can dump the live event stream by linking `NEventBaseLib` and registering a handler proxy — or implement either end against the tables above with plain Win32 mappings + `EventModify`.
- A malformed/large record cannot crash the framing (bounds-checked everywhere: `Pack` max, ring capacity check, split-wrap copies), but the bus has no flow control: ring-full simply rejects with `NPROC_MSG_RESULT 6` — flooding a peer's bus starves its legitimate events. Worth remembering as a stability (not security boundary) fact.


## Data-flow edges

- **In:** `IPILib.dll` (typed layer, 12 imports incl. `NProcMsgForwarder/Receiver`, `NProcSharedMemory`), app services.
- **Out:** coredll (events/mappings), `NStandardLib` (sync + mappings).

## Key strings of interest

- `'NEventTransmitter: LargeEv AllocError'`, `'NEventQueueExtInfo::Run - RegisterProcBit failed'`, `'NProcFuncStub::ParseMsg Error'`, `'ProcSanity Err: '` (full set in local scan).

## Open questions

1. **RESOLVED (static) 2026-12-30** — see [Wire structures](#wire-structures): record = `[u32 eventId][u32 dstSlot][payload]` over the `NProcMsgQueue` ring (`[1B spare][u32 len LE][payload]`, cursor quirk, `EventModify` notify), funcId 0–4, large events via `NLARGE_SIZE_EVENT_MEM_%d`. Remaining static: full `NEVENT_TBL`/`NPROC_TBL` entry layout beyond what the use-sites prove (a pass over `NSystemInfoLib.dll`); byte-level channel slot-stamp (vtable page zeroed in the RAMIMAGE copy). A runtime dump via `NEventWatcher` remains the cross-check.
2. Live queue/channel names per domain — **naming patterns settled 2026-12-30** (`NMSG_MEM/SYNC/WAIT_%s` with upper-cased process names, `NLARGE_SIZE_EVENT_MEM_%d`, `CLS_FUNC_PROXY_%X_%X_MEM`); enumeration of the live set is a runtime task (any `CreateFileMappingW`-aware tool can list them).
3. `NProcSanityChecker` watchdog behavior.

## Evidence log

- 2026-12-28 — export + string reconstruction; message-forwarder API surface proven; wire layout deferred.

- 2026-12-30 — **wire-format deep pass** (NEventBaseLib.dll + NStandardLib.dll, Hex-Rays): NEvent base 16 B (+8 timestamp, +12 eventId); NSendEventInfo 5×u32 {procId, seq, tbl[5], tbl[4], procBit}; record `[u32 eventId][u32 dst][payload]` staged once in a 1032-B buffer (0x408 cap both ends); fan-out = procBit bits over SetSlot-assigned channels; >1024 B → `NLARGE_SIZE_EVENT_MEM_%d` (key = seq) with 3×u32 ref, watcher open→post→free; named trio `NMSG_MEM/SYNC/WAIT_%s` (upper-cased name), mutex around AddMsg/GetMsg, `EventModify(h,3)` notify; ring = `[u16 queueCount][u16 stride]` + queue headers (cap/read/write/data-VA at +8/+12/+16/+20), messages `[1B spare][u32 len][payload]`, cursor+=len+4, empty⇔cursors equal, split-wrap copies; NPROC_MSG_RESULT 0/1/2/3/4/5/6 mapped; funcId space 0=event / 1-4 sanity-quit-abend control; RPC proxy lane `CLS_FUNC_PROXY_%X_%X_MEM`; RTTI proves `NEventQueue`/`NEventQueueExtInfo` are internal channel classes; NEVENT_TBL entries 8 B from use. Caveat: several .rdata pages read zero in the RAMIMAGE copies — format strings recovered from the raw module file instead. OQ 1 closed (static), OQ 2 naming half closed.
