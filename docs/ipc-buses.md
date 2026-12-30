# IPC & Buses

Evidence base: IHU 3.2 RAMIMAGE modules — Hex-Rays + export/string analysis 2026-12-28 (wave **W2**). Module-level detail lives in the reports: [iccom_if](modules/iccom_if.md) · [SharedMem](modules/SharedMem.md) · [shm](modules/shm.md) · [NStandardLib/NProcSharedMemory](modules/NStandardLib.md) · [NEventBaseLib](modules/NEventBaseLib.md) · [IPILib](modules/IPILib.md) (+ [generated IPI catalog](modules/ipi-event-catalog.md), [import graph](modules/import-graph.md)).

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
            NDEV[NDeviceLib<br/>NSubCpu* — SH-core events]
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
    NDEV --> NEV
    SMEM --> DRV
    ICC --> DRV
    NDEV -.LPC1: via lpcrt/lpcd.-> ICC
    DRV <--> XC
```

## L1 — RTDS CpuCom: the cross-core channel {#sh-core}

The R-Car's multicore framework (**RTDS**, Renesas) bridges M-CPU ↔ SH core through **two** kernel stream devices, both present in ROM: **[cpucom.dll](modules/cpucom.md)** (`CPM1:` — CpuCom messages + shared-memory plumbing, interrupt via SICR/SYSINTR) and **[MmngrDrv.dll](modules/MmngrDrv.md)** (`MEM0:` — shared-memory allocator + IPMMU translations, used by FDPM/OMX buffer paths). Both are registered in `Drivers\BuiltIn` (readable as plaintext strings inside `default.hv` — see the MIKE correction in [Boot & OS](boot-os.md#registry-hives) and the [cpucom report](modules/cpucom.md)). `cpucom.dll` init does **not load any file** — it verifies a handshake: physical register `0xFFEF0040` must read **`0xE8080000`** (mirroring the SH-side base `0x80080000`), else `"SH.bin is not loaded"`. `SH.bin` is the SH-4A firmware (`RTFM_SH4A_RCH200`, ANC/audio-DSP), staged into the SH core by the **pre-kernel** loader from image banks found at the eMMC tail (`0x166000000`/`0x167000000` — [hardware & storage](hardware-storage.md)); no file named `SH.BIN` exists anywhere in the capture (full-eMMC/NOR/FAT-8.3 sweeps). [analysis: decompile + exhaustive scan — [cpucom](modules/cpucom.md)] Three user-mode faces of `CPM1:`: [analysis]

- **Messages** — `iccom_if.dll`: `iccom_drv_app_new` opens `CPM1:`; `iccom_drv_app_send_message` does `IOCTL_CPUCOM_SEND` (code 1; 36-byte request: destination, sender `procId` from `GetKData(8)`, payload ≤ **2020 B**, optional reply buffer) → waits on the named reply event **`EVENT_NAME_<procId>`** (10 s timeout) → `IOCTL_CPUCOM_RECEIVE` (code 2). Synchronous request/reply. Cross-core liveness via `watch/terminate_fatal_error`.
- **Memory** — `SharedMem.dll`: `rtds_memory_drv_app_init(size, physaddr)` (4 KiB-aligned) → `IOCTL_CPUCOM_MEMALLOC` (code 5); plus VA↔phys translation helpers for handing addresses to the SH core.
- **Sub-CPU protocol** *(new in W3; lanes named in W4)* — `lpcd.dll` (stream driver; `lpcrt.dll` is the only module naming `LPC1:`) dynamically loads `iccom_if.dll`; **`NDeviceLib.dll`** wraps the protocol into `NSubCpu*` classes and injects incoming messages onto the L3 bus as **`NSubCpuEvent`s** (numeric EventIDs; dispatcher thread `NSubCpuHandler`). This is how vehicle signals reach `VehicleFunction.exe`, which touches no cross-core API directly. The handler host is **`NEventWatcher.exe`**, whose strings name the lanes: `SUB1:` (+`I2CCMDRCVEVNT`), `SUB2:` (+`USBCMDRCVEVNT` — matching driver `SUBCPU_SCIF`, `Prefix=SUB`, `Index=2`), `IPC1:`, and an LVDS lane [analysis: [NEventWatcher](modules/NEventWatcher.md)] — the W3 "which device does NDeviceLib talk through?" gap is closed on the M-CPU side. [report: NDeviceLib](modules/NDeviceLib.md)

`shm.dll` composes the first two: registry-driven config (`HKLM\<path>` → `Key` → subkey with `Prefix=SHM`; tuning incl. **`RecAreaPhysAddr`** recording-ring base), a monitor thread, and fatal-error hooks — loaded by **device.exe** as built-in driver `SHM` (no app importers). [analysis: shm report]

The vehicle-side chain is **CAN → VCPU (decoder) → SH core → ICCom → M-CPU**: the VCPU decodes CAN and feeds the SH core over serial (shm.dll carries `[UART][VCPU]`-tagged error ledgers [analysis]); the SH core (SH-4, firmware in the eMMC tail — [hardware & storage](hardware-storage.md)) relays pre-decoded scalars, with UDS tunneled as events. The radio stack also lives SH-side (see [Connectivity](connectivity.md)). From the M-CPU's view the whole vehicle is *only* these ICCom/mailbox interfaces — surfaced to apps as `NSubCpuEvent` EventIDs ([NDeviceLib](modules/NDeviceLib.md)); the telematics module (TEM) rides the same lanes down to a UDP command bus on the car Ethernet ([Connectivity §telematics](connectivity.md#telematics)). Message-ID space is VCPU/SH-side → open (community has partial empirical tables, e.g. RPM in a 35-byte message — [vehicle data](vehicle-data.md#rpm-claim)).

## L2 — `NProcSharedMemory`: named mappings, no ACL

The whole in-M-CPU world shares memory through `NProcSharedMemory` (`NStandardLib.dll`): [analysis — proven]

- `Open(name)` = `CreateFileMappingW(INVALID_HANDLE_VALUE, NULL, PAGE_READWRITE, name)` + `MapViewOfFile` — **plain WEC7 named page-file mapping, no security attributes** → any process knowing the name gets read-write access.
- `Alloc(name,size)` writes a **4-byte size header**; the usable region starts after it.

This is why the [Security](security.md) posture says "shared memory is unguarded" — it is now proven, not inferred.

## L3 — `NEventBaseLib`: the event bus

Nokia-heritage event bus over L2 [analysis]:

- **Queues:** `NEventQueue` + `NEventQueueExtInfo` — internal per-destination channel classes inside `NEventTransmitter` (RTTI `.?AVNEventQueue@@` proves them; no exports); subscribers register **process bits** (`RegisterProcBit`) managed by `NProcessManager`; watchers (`NEventWatcher`) dispatch to `NEventHandler`s keyed by funcId; oversized events (> 1024 B packed) spill to a named mapping `NLARGE_SIZE_EVENT_MEM_%d` and the ring carries only a 3×u32 reference. **Full record/ring/funcId layout: [NEventBaseLib § Wire structures](modules/NEventBaseLib.md#wire-structures)** [analysis 2026-12-30].
- **Pipes:** `NProcMsgForwarder::Connect(name)` / `SendMsg(buf,len,queueIdx)` ↔ `NProcMsgReceiver::Create(name)` / `ReceiveMsg(buf,len,…)` — named point-to-point channels (implemented in NStandardLib); a bus is a named trio `NMSG_MEM_%s` + `NMSG_SYNC_%s` + `NMSG_WAIT_%s` (upper-cased process name), records `[1B spare][u32 len][payload]` in a wrap ring, notified with `EventModify(h,3)`; plus `NProcFuncStub`/`NProcFuncProxy` for RPC-style dispatch (funcId 0 = events, 1–4 = sanity/quit/abend control).
- Channel/queue **names are caller parameters** — no runtime registry, but the identity space is itself compiled in: [NSystemInfoLib](modules/NSystemInfoLib.md) holds 32 process bits (+ 39 `EXTERNAL_PROC_%02d` dynamic slots), 49 device-handler ids and a **124-entry `NEVENT_TBL` routing catalog** (id → default destination mask + owning handler; the whole sub-CPU vehicle-signal plane shares id 80 `NSubCpuHandler`). Naming formats proven 2026-12-30 (`NMSG_*_%s` trio over upper-cased names, RPC proxy pattern); live-name enumeration is runtime and trivial [analysis].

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

Volvo native apps register as FDB ("function database") services via `UICommonLib.dll`: the `UserInterfaceCommon::FunctionDB{Client,Queue,SharedInfo,PanelInfo}` class family over named shared queues/events (`UI_FUNCDB_SERVER_REGISTRATION`/`…_UNREGISTRATION`, `UI_FUNCDB_SERVER_FUNCWAIT_%02d`, `UI_FUNCDB_SERVER_FLIPWAIT_%02d`, `UI_FUNCDB_SERVER_REQUEST_DRAW`, `UI_FUNCDB_CLIENT_{EVENTWAIT,FUNCWAIT}_NAME`) [analysis: UICommonLib strings, W4].

**HMIManager's built-in client whitelist — verified from the firmware string table (25 names, W4 2026-12-29, corrects the earlier ~35 community estimate):** `ANDROIDAUTO, RSM, DiPO, Telematics, OTAManager, COMMUNICATION, WLAN, QtArbiter, DIM, MapUpdate, DTV, Messaging, COMMMANAGER, BROWSER, DTS, Navi, TOM, Player, VF, ADB, TEL, Radio, AMM, BT, DIAG` (sic — `COMMMANAGER` typo shipped in firmware). Same table region carries the `APS_SharedMem*` names + `HMIManagerProcWait`. The names mirror the IPI `APLNAME` catalog one-for-one — the whitelist is essentially the known-app list [analysis].

**FDB is whitelisted; L1–L4 are not** — the asymmetry stands as a [Security](security.md) finding: homebrew cannot register FDB services (hence tiles/own-window are the lanes), while shared memory + NEvent/IPI remain open [community: OpenIHU; analysis].

## Telema / VCM events

Radio-side WiFi control rides the VCM UDP protocol (state machine + 7-byte header in [vcm-simulator](https://github.com/sls13n/vcm-simulator)) [community].

## Who talks to what

Static answer (which process imports which bus DLL): **[import graph](modules/import-graph.md)** — generated. Runtime subscription topology remains open.

## Open questions

1. **RESOLVED 2026-12-28 (W2):** `CPM1:` = `cpucom.dll`, `Drivers\BuiltIn\CPUCOM` (plaintext hive cells; [cpucom](modules/cpucom.md)).
2. ICCom message-ID space ↔ SH-core CAN decode (biggest unknown; cross-check against community VCPU samples). *W3: static handle = `NSubCpuEvent` EventIDs + VF dispatch table; runtime handle = logger app.*
3. **RESOLVED (static) 2026-12-30:** record/ring/funcId layout proven from both endpoints → [NEventBaseLib § Wire structures](modules/NEventBaseLib.md#wire-structures); runtime dump stays a cross-check ([NEventWatcher](modules/NEventWatcher.md)).
4. Live names: L2/L3 regions + IPI channels (runtime enumeration — formats known since 2026-12-30, values runtime).
5. `shm.dll` `RecArea*` ring contents (candidate raw-signal buffer).
6. **RESOLVED (static half) 2026-12-28 (W4):** the device opens live in the handler host — `NEventWatcher.exe` opens `SUB1:/SUB2:/IPC1:` (+LVDS thread; `SUB2:`↔`SUBCPU_SCIF`) and receives via `NSUBCPU_RCV_EVENT_NAME_2` ([NEventWatcher](modules/NEventWatcher.md)). Remaining runtime: which lane carries which payload class; probe-trip handle snapshot.
7. Per-handler **`DiagControl`** fan-out: `NDiagSystem::DiagControlSync` reaches every device handler's diag virtual (incl. APIX2 status) — does anything authenticate the caller? *(runtime experiment — same bundle as OQ32)* → [NEventWatcher](modules/NEventWatcher.md#homebrew-notes)
