# Module dossier: `IPILib.dll`

**Status:** analyzed (surface) — catalog generated
**Buckets:** ipc-bus — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · export analysis 2026-12-28. Full machine-generated domain/event tables: [IPI Event Catalog](ipi-event-catalog.md).

## Role

**IPI = Inter-Process Interface** (Nokia-platform naming): the platform-wide **typed event-object bus** — 8,192 named exports / 1,028 classes / 39 domains (see [generated catalog](ipi-event-catalog.md)). It is *not* an inter-core channel despite the name — the SH-core hop is ICCom ([dossier](iccom_if.md)). [analysis]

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
