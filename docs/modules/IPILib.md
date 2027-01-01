# Module report: `IPILib.dll`

**Status:** analyzed (surface) — catalog generated
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · export analysis 2026-12-28. Full machine-generated domain/event tables: [IPI Event Catalog](ipi-event-catalog.md).

## Role

**IPI = Inter-Process Interface** (Nokia-platform naming): the platform-wide **typed event-object bus** — 11,280 named exports / 1,028 classes / 39 domains (see [generated catalog](ipi-event-catalog.md)). It is *not* an inter-core channel despite the name — the SH-core hop is ICCom ([report](iccom_if.md)). [analysis]

## Transport (proven)

IPILib imports from [NEventBaseLib](NEventBaseLib.md): `NProcMsgForwarder` (`Connect/SendMsg`), `NProcMsgReceiver` (`Create/ReceiveMsg`), `NProcSharedMemory` (`Alloc/Open`), `NEvent*` — so each IPI conversation is: typed event object → packed → named message channel / shared memory underneath. Region/channel names are **caller-chosen parameters** (no static region strings in-module). [analysis]

## Shape of the API

- Event classes: `IPI_<Domain>[Reply|Request]…Event`, ctors/copy-ctors/serializers (`GetSize`), `DoAction@…Event` dispatching to `IPI_<Domain>ReplyEventReceiver::On<Domain>Event` virtuals.
- Static senders: e.g. `IPI_Navi::NotifyLowFuel(byte, byte)`, `IPI_HMIManager::NotifyImportEndEvent(result)`, `IPI_Navi::ImportDestAndRoutes(struct&)`.
- Per-domain external interfaces: `IPI_<Domain>ExtIF` + `IPI_<Domain>ExtIFMsgParser` (message-parser plug-ins for foreign endpoints).
- Domains & counts: see generated catalog.

## Data-flow edges

- **In/Out:** every major M-CPU process (VehicleFunction, HMIManager, Navi, Telematics, Radio, BT, Qt side via `QtVictoriaIF`) — see [import graph](import-graph.md).

## Open questions

1. Enumerate live IPI channel names + which process listens where (runtime dump + subscription trace).
2. Serialization format of event objects (`GetSize` implies packed binary — recover via one domain end-to-end).

## Evidence log

- 2026-12-28 — transport confirmed via imports; catalog generator built; domain taxonomy published.
- 2026-12-31 — **export census corrected (issue #3, credit daifuku-labs)**: this dossier's 8,192-name figure was pefile's default `MAX_SYMBOL_EXPORT_COUNT` cut, not the module's real surface. Raw export directory + raised cap: **11,280 named / 0 ordinal-only** (the previous '1,662 ordinal-only' were cut names). Class count 1,028 unchanged (ctors sort first, so every class was already visible) — what the cut hid were *methods*: sender (static) functions **367 -> 854**, the whole P-Z range (`Request*`/`Set*`/`Send*`/`Update*`). Catalog + defs regenerated with `max_symbol_exports=0x100000` in every `pefile.PE()` call; cross-checked against the reporter's independent bench (IHU 3.2 JP-market 2020 S60: same truncation signature).
- 2026-12-31 - **cross-build delta (issue #3 follow-up, credit daifuku-labs)**: the reporter's two-image JP bench diffed this def by export name - the 2020-01-27 build is **identical in name set** to ours (11,280, zero symmetric difference, different hashes; likely sibling market builds, our `AndroidAuto.exe` links 19:34:59 UTC vs their 19:25 the same day); the 2021-09-08 build adds exactly **47 names in one new family, `IPI_CamEvRecv`** (8 classes; sender `NotifyCameraActivationEvent(int)`) - Korean-market camera support (same build: HMIManager `PAC360KR`, CamEvRecv `Enter Backing Event Korea`). Re-verified: all 47 absent from our def. Table + analysis → [IHU Generations §3.2 cross-build drift](../ihu-generations.md#32-cross-build-drift-2026-12-31-community-bench-cross-check).
- 2027-01-01 - bank provenance (issue #3 follow-up, credit daifuku-labs): both banks of this dump export the same 11,280 names - side A `89b5f19517df` PE 2019-02-07 (the def-kit source) and side B `be6bfe087803` PE 2020-01-27 (whose `NDeviceLib` is the 9,497-name build `74a290ba0f5c`) - so the name plane moves **only** in the Sep-2021 release (+47 `IPI_CamEvRecv`); the '2020-01-27 sibling' note above refines accordingly: our side A is the sibling of the reporter's *February-2019* build → [IHU Generations §three-build timeline](../ihu-generations.md#the-three-build-name-plane-timeline-2027-01-01).
