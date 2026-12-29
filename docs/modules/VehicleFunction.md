# Module dossier: `VehicleFunction.exe` (vehicle-signal hub)

**Status:** analyzed (interfaces + wiring)
**Buckets:** vehicle-data — **Present in:** RAMIMAGE ☑ / SWDL ☑ (boot group g2)
**Evidence base:** IHU 3.2, RAMIMAGE bank A; import-table analysis + string catalog 2026-12-28 (wave **W3**); IDA session for dispatch table pending.

## Role

The single hub between the vehicle and the head unit: receives **decoded CAN scalars as sub-CPU events**, owns ~140 `VF*Handler` signal state machines (timers, timeouts, warning logic), and republishes results three ways — **APS shared memory** (for everyone, incl. Qt tiles), **typed IPI events** (Navi/HMI/Telematics), and FDB service events (HMIManager lane) [analysis].

## Wiring (import table, counts) [analysis]

| Import DLL | Count | Role |
|---|---:|---|
| `AppSettingLib.dll` | **596** | 233 × `APS_UserDataEditor::Set*` (writes), 159 × `LocalConfigGetter`, 99 × `UserDataSetting`, 96 × `CarConfigGetter` reads |
| `IPILib.dll` | 129 | `IPI_VFRequestEventReceiver` (inbound requests), `IPI_Unknown{Request,Reply}EventReceiver`, **100+ `IPI_TELEM*` handlers — VF also relays telematics↔WLAN/PSIM commands** |
| `NEventBaseLib.dll` | 6 | `NEventHandler` (Push/Post/EventWaitLoop) |
| `NDeviceLib.dll` | 2 | **`NSubCpuEventCallback`** + `NDeviceLibInitializer` — the SH-core signal inlet ([dossier](NDeviceLib.md)) |
| `UICommonLib.dll` | — | FDB service base (`UserInterfaceCommon`, chart events) |
| `NStorageLib.dll` | 10 | `NBackupEventCallback` (backup/restore of VF state) |
| `AuditLogLib.dll` | 1 | audit trail |

Notably absent: any import of `iccom_if`/`shm`/`SharedMem` — **VF never touches the cross-core layer directly**; `NDeviceLib` is the sole vehicle inlet [analysis].

## Signal flow

```mermaid
sequenceDiagram
    participant SH as SH core
    participant ND as NDeviceLib (in-proc)
    participant VF as VehicleFunction
    participant APS as APS shared memory
    participant IPI as NEvent/IPI bus
    SH->>ND: CPM1: message → NSubCpuEvent (EventID, payload)
    ND->>VF: NSubCpuHandler → NSubCpuEventCallback
    VF->>VF: VF*Handler state machine (timer/timeout logic)
    VF->>APS: APS_UserDataEditor::Set* (live mirrors)
    VF->>IPI: typed IPI events (e.g. NotifyLowFuel)
```

## What it publishes into APS (live mirrors) [analysis]

`SetCurrentFuelConsumption`, `SetAvgFuelConsumption`, `SetTirePressure` (profile-indexed), `SetVINCurrent`, speed/distance mirrors, ADAS status tags (`GetLDW/LKAStatus`, `GetDIMONStatus` in `LocalConfig`). **No fuel-*level* setter exists** — the gauge percentage is computed SH-side and consumed via events; APS keeps only *type*/volume/temperature configuration and consumption values. Consequence for the runtime test: watching `APS` fields gives you consumption/tire/VIN live, but fuel *level* must be caught on the event path ([layout](aps-layout.md) · [runtime procedure](../vehicle-data.md#runtime-test-procedure-pending-car-trip)).

## Secondary duty: telematics command relay

The `IPI_TELEM*` receiver surface (`NotifyCommandWLANMode`, `PSIMState/SignalStrength/PhoneOperationMode`, `WorkshopWlanDetected`, `DownloadStatus`, `ConnectWorkshopWlan`, `RequestDiagCommandToTelematics`…) shows VF acting as command relay between Telematics (PSIM modem) and WLAN/diag consumers — relevant to W5 connectivity as a side-effect surface [analysis: import names].

## Open sub-questions

1. EventID ↔ `VF*Handler` dispatch table (IDA deep pass) — would hand us the SH-side signal ID catalog for free.
2. Which IPI *request* events VF answers (on-demand getters for HMI).
3. `NSubCpuSystem::SendCmd` uses from VF (requests *to* the SH core — e.g. TPMS calibration start?).

## Evidence log

- 2026-12-28 — import census, no-direct-ICCom finding, telematics relay noted.
