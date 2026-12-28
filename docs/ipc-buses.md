# IPC & Buses

Evidence base: IHU 3.2 RAMIMAGE module exports/strings (static study, 2026-12-28). **Status: seeded — deep dive planned as wave W2.** This page is the connective tissue of the whole platform: nearly every data flow in this wiki rides one of these layers.

## Topology

```mermaid
flowchart LR
    subgraph M-CPU ["M-CPU (WEC7)"]
        subgraph apps [Applications]
            VF[VehicleFunction.exe]
            HMI[HMIManager]
            NAV[Navi]
            QT[Qt apps via QtArbiter]
        end
        IPILib[IPILib.dll — typed events]
        NEV[NEventBaseLib + NProcSharedMemory]
        SHM[shm.dll]
        ICCOM[iccom_if.dll]
    end
    SH[SH-core — CAN / radio / real-time]
    SH <-->|ICCom mailboxes| ICCOM --> SHM
    IPILib --> NEV
    VF & HMI & NAV & QT --> IPILib
    VF -->|named regions APS_SharedMem*| APS[(shared memory)]
```

## The M-CPU and the SH-core

The R-Car side ("M-CPU") runs WEC7 and all apps documented here. A second **SH core** owns real-time vehicle interfaces (CAN gateway side) and the radio stack; there is **no 802.11 driver and no CAN decoder in the 407-module ROM** — zero known Wi-Fi chipset signatures appear anywhere in the image [analysis: full-image signature scan, moonlight-ihu-feasibility §8]. Vehicle data therefore arrives from `SHCORE` already decoded, as events/messages.

**`iccom_if.dll`** is the M-CPU endpoint of the inter-core channel. Exports [analysis]:

| Export | Role |
|---|---|
| `iccom_drv_app_new` / `iccom_drv_app_delete` | register an app endpoint on the ICCom transport |
| `iccom_drv_app_send_message` | send to the peer core |
| `iccom_drv_app_watch_fatal_error` / `terminate_fatal_error` | cross-core liveness |

`shm.dll` (exports `SHM_Init/Open/Close/IOControl`) sits on top of ICCom + `SharedMem.dll` and presents named shared regions as a stream device [analysis]. **Open:** the backing kernel driver, mailbox physical layout, and numeric message ID space (→ [open questions](open-questions.md)).

## Named shared memory — `NProcSharedMemory`

The foundation layer, in `NStandardLib.dll`: `Alloc(name, size)` / `Open(name)` / `Close` — **name-addressed shared regions, no access control** (WEC7 has no per-process memory ACLs) [analysis: consumer call-sites in AppSettingLib, IPILib]. Any process that knows a region name can open it. This single fact drives the security posture across this wiki.

## Event bus — `NEventBaseLib` + `IPILib.dll`

`IPILib.dll` is the platform's typed message bus built on NEvent objects over `NProcSharedMemory`. Its ~1,300 exports are event classes with a consistent shape [analysis]:

- **Pattern:** `IPI_<Domain>Request…Event` / `IPI_<Domain>Reply…Event` / `IPI_<Domain>Notify…Event`, matched by `IPI_<Domain>RequestEventReceiver` / `ReplyEventReceiver` subclasses; `IPI_RESULT` return codes; ExtIF message parsers per domain.
- **Domains** (`IPI_APLNAME_*`): ADB (phonebook), AMM (audio source mgr), AV, BROWSER, BT, CAMERA, COM, DIAG, DIM (instrument cluster comms), DLNA, DTV, FIM, HMI, ICD, IPODPLAYER, MAPUPDATE, MIRRORLINK, MSG, NAVI, OTAM, RADIO, RESOURCE_MANAGER, TEL, TELEMATICS, TOM, UGW, **VF (VehicleFunction)**, VOICE, WLAN, QTARBITER.

Worked example — the low-fuel event that Navi consumes (so it can offer stations / warn):

```mermaid
sequenceDiagram
    participant SH as SH-core
    participant VF as VehicleFunction
    participant NAV as Navi
    SH->>VF: signal (via iccom/shm — numeric IDs)
    VF->>NAV: IPI_Navi::NotifyLowFuel(byte fuelState, byte arg)
    Note right of VF: static export, IPILib — VehicleFunction.exe imports it
```
[analysis: import table of VehicleFunction.exe + IPILib exports]

## HMI function DB (FDB) — the HMIManager lane {#hmi-fdb-lane}

Volvo native apps register as "FDB servers" with HMIManager through `UICommonLib.dll`: push `UI_FUNCDB_SERVER_REGISTRATION` into the shared queue `UI_FUNCDB_QUEUE_EVENT`, signal `UI_FUNCDB_CLIENT_EVENTWAIT_NAME`, wait on `UI_FUNCDB_SERVER_FUNCWAIT_<id>`. HMIManager only accepts process names from a built-in ~35-client allow-list — **a new exe cannot become an HMI screen**, which is why homebrew draws its own topmost window or ships as a Qt tile [community: OpenIHU `system-notes.md`].

Note the asymmetry: the **FDB lane is whitelisted**, but the shared-memory and IPI lanes are not [analysis] — see [Security](security.md).

## Telema / VCM events

Radio-side control (WiFi enable etc.) rides a UDP/TCP "VCM" protocol with state machine documented by the community in [vcm-simulator](https://github.com/sls13n/vcm-simulator) (7-byte header wire format) [community].

## Open questions

1. ICCom backing driver + mailbox physical addresses; message ID catalog (W2).
2. NEvent wire format over `NProcSharedMemory` (region naming, headers).
3. Full IPI event catalog per domain (generated from IPILib exports — tooling ready).
4. Which processes actually subscribe to which IPI domains (import-graph + runtime).
