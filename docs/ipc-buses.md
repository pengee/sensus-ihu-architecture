# IPC & Buses

Evidence base: IHU 3.2 RAMIMAGE modules — Hex-Rays + export/string analysis 2026-12-28 (wave **W2**). Module-level detail lives in the dossiers: [iccom_if](modules/iccom_if.md) · [SharedMem](modules/SharedMem.md) · [shm](modules/shm.md) · [NStandardLib/NProcSharedMemory](modules/NStandardLib.md) · [NEventBaseLib](modules/NEventBaseLib.md) · [IPILib](modules/IPILib.md) (+ [generated IPI catalog](modules/ipi-event-catalog.md), [import graph](modules/import-graph.md)).

The platform's IPC stack, bottom-up — **all four layers proven** at interface level:

## Topology

```mermaid
flowchart TB
    subgraph XC ["SH core side (RTDS peer)"]
        SHC[ICCom + shared memory endpoints]
    end
    subgraph M ["M-CPU (WEC7)"]
        subgraph L4 ["L4 — app-facing"]
            APS[AppSettingLib<br/>APS_SharedMem*]
            IPI[IPILib.dll — typed events]
        end
        subgraph L3 ["L3 — event bus"]
            NEV[NEventBaseLib.dll<br/>NEventQueue + proc bitmask<br/>NProcMsgForwarder/Receiver]
        end
        subgraph L2 ["L2 — shared primitives"]
            NPSM[NProcSharedMemory<br/>= named CreateFileMappingW]
        end
        subgraph L1 ["L1 — cross-core (RTDS CpuCom)"]
            SHM[shm.dll] --> SMEM[SharedMem.dll]
            SHM --> ICC[iccom_if.dll]
        end
        DRV[("CPM1: kernel driver")]
    end
    IPI --> NEV --> NPSM
    APS --> NPSM
    SMEM --> DRV
    ICC --> DRV
    DRV <--> XC
```

## L1 — RTDS CpuCom: the cross-core channel {#sh-core}

The R-Car's multicore framework (**RTDS**, Renesas) bridges M-CPU ↔ SH core through **two** kernel stream devices, both present in ROM: **[cpucom.dll](modules/cpucom.md)** (`CPM1:` — CpuCom messages + shared-memory plumbing, interrupt via SICR/SYSINTR) and **[MmngrDrv.dll](modules/MmngrDrv.md)** (`MEM0:` — shared-memory allocator + IPMMU translations, used by FDPM/OMX buffer paths). Both are registered in `Drivers\BuiltIn` (readable as plaintext strings inside `default.hv` — see the MIKE correction in [Boot & OS](boot-os.md#registry-hives) and the [cpucom dossier](modules/cpucom.md)). `cpucom.dll` init additionally requires the SH-core firmware **`SH.bin`** to be resident — it is *not* in the ROM file section (open question, prime lead for SH-side code). Two user-mode faces of `CPM1:`, both studied: [analysis]

- **Messages** — `iccom_if.dll`: `iccom_drv_app_new` opens `CPM1:`; `iccom_drv_app_send_message` does `IOCTL_CPUCOM_SEND` (code 1; 36-byte request: destination, sender `procId` from `GetKData(8)`, payload ≤ **2020 B**, optional reply buffer) → waits on the named reply event **`EVENT_NAME_<procId>`** (10 s timeout) → `IOCTL_CPUCOM_RECEIVE` (code 2). Synchronous request/reply. Cross-core liveness via `watch/terminate_fatal_error`.
- **Memory** — `SharedMem.dll`: `rtds_memory_drv_app_init(size, physaddr)` (4 KiB-aligned) → `IOCTL_CPUCOM_MEMALLOC` (code 5); plus VA↔phys translation helpers for handing addresses to the SH core.
- `shm.dll` composes both: registry-driven config (`HKLM\<path>` → `Key` → subkey with `Prefix=SHM`; tuning incl. **`RecAreaPhysAddr`** recording-ring base), a monitor thread, and fatal-error hooks. [analysis: shm dossier]

The vehicle-side chain is **CAN → VCPU (decoder) → SH core → ICCom → M-CPU**: the VCPU decodes CAN and feeds the SH core over serial (shm.dll carries `[UART][VCPU]`-tagged error ledgers [analysis]); the SH core (SH-4, firmware in the eMMC tail — [hardware & storage](hardware-storage.md)) relays pre-decoded scalars, with UDS tunneled as events. The radio stack also lives SH-side (see [Connectivity](connectivity.md)). From the M-CPU's view the whole vehicle is *only* these ICCom/mailbox interfaces. Message-ID space is VCPU/SH-side → open (community has partial empirical tables, e.g. RPM in a 35-byte message — [vehicle data](vehicle-data.md#rpm-claim)).

## L2 — `NProcSharedMemory`: named mappings, no ACL

The whole in-M-CPU world shares memory through `NProcSharedMemory` (`NStandardLib.dll`): [analysis — proven]

- `Open(name)` = `CreateFileMappingW(INVALID_HANDLE_VALUE, NULL, PAGE_READWRITE, name)` + `MapViewOfFile` — **plain WEC7 named page-file mapping, no security attributes** → any process knowing the name gets read-write access.
- `Alloc(name,size)` writes a **4-byte size header**; the usable region starts after it.

This is why the [Security](security.md) posture says "shared memory is unguarded" — it is now proven, not inferred.

## L3 — `NEventBaseLib`: the event bus

Nokia-heritage event bus over L2 [analysis]:

- **Queues:** `NEventQueue` + `NEventQueueExtInfo`; subscribers register **process bits** (`RegisterProcBit`) managed by `NProcessManager`; watchers (`NEventWatcher`) dispatch to `NEventHandler`s keyed by funcId; oversized events spill to shared memory (`NEventTransmitter: LargeEv…`).
- **Pipes:** `NProcMsgForwarder::Connect(name)` / `SendMsg(buf,len)` ↔ `NProcMsgReceiver::Create(name)` / `ReceiveMsg(buf,len)` — named point-to-point channels; plus `NProcFuncStub` for RPC-style dispatch.
- Channel/queue **names are caller parameters** — no static registry of names in ROM; enumerate live names at runtime (open).

## L4 — `IPILib.dll`: typed events everywhere

IPI ("Inter-Process Interface") wraps L3 in typed event objects: **8,192 named exports / 1,028 classes / 39 domains** of the form `IPI_<Domain>[Reply|Request]…Event` + `IPI_<Domain>{Request,Reply}EventReceiver` + static senders (`IPI_Navi::NotifyLowFuel(byte, byte)`), with per-domain `ExtIF` plug-ins for foreign endpoints. Domains include: ADB, AMM, AV, BROWSER, BT, CAMERA, COM, **DIAG**, DIM, DLNA, DTV, FIM, HMI, MAPUPDATE, MSG, **NAVI**, OTAM, RADIO, RESOURCE, TEL, **TELEMATICS**, TOM, UGW, **VF**, VOICE, WLAN, QTARBITER — full tables auto-generated: **[IPI Event Catalog](modules/ipi-event-catalog.md)**. [analysis]

ROM-side static importers of IPILib number just six (`VehicleFunction`, `HMIManager`, `Navi_Main`, `UICommonLib`, `CPManager`, `CamEvRecv`; recovery bank adds `Diag.exe`, `UGW.exe`). Notably **the Qt layer is not among them**: `QtVictoriaIF.dll` reaches the platform via `AppSettingLib.dll` + `NEventBaseLib.dll` directly — tiles read APS shared memory and subscribe at raw-NEvent level, bypassing the IPI type layer [analysis: [import graph](modules/import-graph.md)]. The `\SD2\APL` app set is not yet enumerated, so the true subscriber population is understated.

Worked example (unchanged from the seed, now mechanism-complete):

```mermaid
sequenceDiagram
    participant SH as SH-core
    participant CPM as CPM1: (ICCom)
    participant VF as VehicleFunction
    participant BUS as NEventQueue/MsgForwarder
    participant NAV as Navi
    SH->>CPM: decoded signal → ICCom message
    CPM->>VF: RECEIVE (reply to EVENT_NAME_<VF procId>)
    VF->>BUS: typed IPI event NotifyLowFuel
    BUS->>NAV: watcher dispatch (proc bit set)
```

## HMI function DB (FDB) — the HMIManager lane {#hmi-fdb-lane}

(Seeded W0, unchanged) Volvo native apps register as FDB servers via `UICommonLib.dll` shared queues (`UI_FUNCDB_SERVER_REGISTRATION` / `UI_FUNCDB_QUEUE_EVENT` / `UI_FUNCDB_SERVER_FUNCWAIT_<id>`); HMIManager accepts only its ~35-name built-in client list. **FDB is whitelisted; L1–L4 are not** — the asymmetry is a [Security](security.md) finding [community: OpenIHU; analysis].

## Telema / VCM events

Radio-side WiFi control rides the VCM UDP protocol (state machine + 7-byte header in [vcm-simulator](https://github.com/sls13n/vcm-simulator)) [community].

## Who talks to what

Static answer (which process imports which bus DLL): **[import graph](modules/import-graph.md)** — generated. Runtime subscription topology remains open.

## Open questions

1. `CPM1:` kernel driver's module name (hives MIKE-encrypted → runtime device map).
2. ICCom message-ID space ↔ SH-core CAN decode (biggest unknown; cross-check against community VCPU samples).
3. `NEventQueue` record wire layout (next deep pass).
4. Live names: L2/L3 regions + IPI channels (runtime enumeration).
5. `shm.dll` `RecArea*` ring contents (candidate raw-signal buffer).
