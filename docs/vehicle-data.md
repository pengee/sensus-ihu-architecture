# Vehicle Data Plane

Evidence base: IHU 3.2 dump; static study 2026-12-28 (string sweeps across all 411 RAMIMAGE modules, PE import/export analysis, IDA on `PhysicalMemory.dll`). **Status: solid seed — interface-level proven; byte-level layouts pending wave W3.**

**Question this page answers:** *which car information (fuel level, tire pressure, VIN, …) is accessible from the head unit, through what, and what is not there at all?*

## Pipeline

```mermaid
flowchart LR
    CAN[(CAN / vehicle)] --> VCPU[VCPU<br/>CAN decode]
    VCPU -->|serial| SHC[SH-core<br/>relay + audio/ANC]
    SHC -->|"CPM1: mailbox"| LPCD["lpcd driver + NDeviceLib<br/>NSubCpuEvent (EventID)"]
    LPCD --> VF[VehicleFunction.exe<br/>~140 VF signal handlers]
    VF -->|APS_UserDataEditor Set*| APS[AppSettingLib.dll<br/>2,429 accessors, layouts known]
    VF --> CIF[QtVictoriaIF.dll + IVIExtension.dll<br/>QVICIF / QIVI Qt API]
    VF -->|IPI Notify events| PEER[Navi / HMIManager / Telematics]
    APS & CIF --> APP[3rd-party apps]
```

CAN is **not** decoded on the M-CPU — no CAN stack exists in ROM; signals arrive pre-decoded via the SH core (fed by the VCPU over serial — [ipc-buses](ipc-buses.md#sh-core)) as **`NSubCpuEvent`s with numeric EventIDs**, delivered in-process by `NDeviceLib.dll` over the `lpcd`/`lpcrt` ICCom lane ([NDeviceLib report](modules/NDeviceLib.md)) — `VehicleFunction.exe` imports no cross-core API directly [analysis: import table, W3]. `VehicleFunction.exe` (boot group g2) is the hub.

## 1. The signal catalog — `VehicleFunction.exe` handler classes

~140 `VF*Handler` classes enumerate exactly which signals the IHU is provisioned to receive [analysis: class-name strings]. Grouped inventory (class suffix `…Handler` omitted):

??? example "Full VF handler catalog (string catalog, click to expand)"

    **Fuel / energy:** FuelLevelIndication, FuelLevelWarning, EngineRawFuelConsumption, EngineFilteredFuelConsumption, FuelHeaterFuelConsumption, FuelHeaterFuelConsumptionDurgcyc, FuelConsumptionSignalTimeout, EnergyConsumption(+Timeout), EnergyRegeneration, HVBatteryUsageModeActiveSignal(+Timeout/Timer variants), HVBatteryMenuDisplayTimer, HVBatteryUMActiveTimer, SCRMaxFillingVolume, SCRTankVolume (AdBlue)
    **Engine/drivetrain:** EngineOilLevelIndication, EngineOilLevelTimer, EngineStartStopInhibition, StartStopSignalTimeout, DriveMode* (AWDForPHEV, PureForPHEV, PowerForPHEV, SaveForLaterForPHEV, XCPropulsion, XCDeactivationTimer, RotaryButton*, ButtonStuckTimer, ConfirmationTimer, ActivationTimer, SignalTimoutDetection), ESCSportStateChange, EscSportModeSignalTimeout, SteerWarning, FrontAxelWarning, RearAxelWarning, RoadFriction* (Indication, AudibleFeedback, InfoSignalTimeout, InformationSignalTimeout), PowerFlowIndication, PowerLevel
    **Wheels:** TirePressureData, TirePressureFrontLeft/Right, TirePressureRearLeft/Right, iTPMSSystemStatus, iTPMSCalibrationStatus/WarningStatus/AliveTimeout, ITPMSCalibrationResponseTimer, TPMSCalibrationProgress, TpmsCalibrationStateThreeTimer
    **Motion & distance:** VehicleSpeed, VehicleMotion, DistanceTravelled, NewTripCondition, TripStatisticsTimer, TripStatisticsDurationUpdateTimer, PeriodicSignal
    **Cabin/comfort:** TurnIndicator, WiperStackWiperPosition, WindscreenWiperPosSignalTimeout, ThirdRowLeftSeatBelt, ThirdRowRightSeatBelt, ThirdRowSeatFoldSignalTimeout, PassengerSeatOccupancy, PassengerAirbagSwitch, RearSunCurtainTimer, DayOrNight, DisplayIlluminationTransition, SymbolIlluminationLevel, ManualTrailerLampActivation/Availability, TrailerDirectionIndication, TrailerLampCheckStatus/Timer
    **Security/locking:** VehicleDoorLocked, PrivateLockingActivationTimer/Reminder/Reset/StatusSignalTimeout, PassiveArmingDeactivationReset, NotificationNumber
    **ADAS:** AccActiveSignal(+ConditionTimer), AccAndTjaHandsOffWarning, AccBrakeCapacityWarning, AccBrakeReleaseTimer/Warning, AccCancelWarning, AccSignalTimoutDetection, AdaptiveCruiseControlAllowedState, AdjustSpeedLimitSignalStatus, SpeedlimitAdaptSignal(+Timeout), RoadSpeedLimitSignalTimeout, VehicleSpeedControlSignalTimeout, CurveSpeedAdaptSignal(+Timeout), CurveSpeedWarning* (Status, AudibleFeedback, SignalTimeout), CSWSignalTimeoutDetection, LaneDepartureWarningStatus(+SignalTimeout), LaneKeepingAidStatus(+SignalTimeout), LDW/LKA/DAS SignalTimeoutDetection, TrafficSignInformationSignal(+Timeout), TSISpeedLimitWarning, TSINoEntryWarning, DriverImpairmentMonitor* (Indication, AudibleFeedback, SignalTimeout), DIMONStatusSignalTimeout, DriverPerformanceLevelSignal, DistanceAlertStatus(+SignalTimeout), LateralMovementWarning, HUDStatusSignalTimeout, CarModeChange, MemorySwitchConfirmation, PaneErrorStateSignalLCMAOn

**Engine RPM is not among them — see [the RPM question](#rpm-claim).**

## 2. Native app layer — `AppSettingLib.dll` (APS)

The de-facto C++ API over named shared memory, used by Volvo apps *and* by the Qt layer [analysis: import graph].

- Regions (`NProcSharedMemory` names, no ACL): `APS_SharedMemMemory`, `APS_SharedMemMemoryUserData`, `APS_SharedMemMemoryProfileData` (+ `…Sub`, `…SyncObj*` variants) [analysis: string catalog]
- Accessor classes: `APS_SharedMemoryCarConfigGetter`, `APS_SharedMemoryLocalConfigGetter`, `APS_SharedMemoryUserDataPersonalSettingsGetter`, `APS_SharedMemoryGetter` (+ Setter twins — **the bus is read/write**; treat as read-only in apps)
- **2,429 unique Get/Set methods** [analysis: export enumeration]. Vehicle-relevant examples: `GetFuel` (type), `GetFuelTankVolume`, `GetFuelOperatedAdditionalHeater`, `GetCurrentFuelConsumption`, `GetAvgFuelConsumption`, `GetTirePressure`, `GetOilLevelSensor`, `GetTyrePressureMonitoringSystem`, `GetAdjustableSpeedLimiter`, `GetMaxVehicleSpeedLimitation`, `GetAutomaticLockingBySpeed`, `GetDistanceAlert`, `GetAddFuelHeterData`, unit getters (`GetSpeedUnit*`, `GetFuelConsumptionUnit*`, `GetPressureUnit*`)
- **Field offsets are now recovered statically:** every accessor compiles to `lock → base=*(this+4) → *(T*)(base+CONST)` (IDA-verified pattern; the constant is sometimes split across two `ADD`s) — **1,130/2,429** offsets auto-extracted into the generated **[APS field layout](modules/aps-layout.md)**. Anchors: `GetFuel` (fuel *type*) = `CarConfig`+`0xAFA` inside a coherent u8 config block (`GetEngine` `0xAF9`, `GetFuelTankVolume` `0xB00`, `GetPropulsionType` `0xB02`); `Get/SetTirePressure` = `UserDataPersonalSettings`+`0x10C6` (profile-indexed) [analysis: IDA + capstone, 2026-12-28].

**Fuel level specifically — settled statically: it is not in APS.** VF holds the `FuelLevelIndication`/`FuelLevelWarning` handlers and Navi receives `IPI_Navi::NotifyLowFuel`, but across all 2,429 accessors **no fuel-level setter or field exists** — the gauge percentage never enters shared memory; only consumption values and tank *configuration* do [analysis: setter census over VF's 233 `APS_UserDataEditor::Set*` imports]. Locating the live value is therefore an **event-capture** job — procedure below.

## 3. Official Qt layer — QIVI / QVICIF

For Qt (store) apps, `QtVictoriaIF.dll` (QVICIF*) + `IVIExtension.dll` (QIVI*) in `\SD2\APL` define the supported surface; `.def` files ship with the community SDK [analysis of carved binaries: see [App Platform](app-platform.md)].

| Class | Methods / Qt signals |
|---|---|
| `QIVI(Q)CIFCarSignal` | `requestPowerModeStatus` → `notifyPowerModeStatus`; `info`/`infoExtension` (doors, **tire pressure**, per `QVICIF_CarSignal_Info_TirePressure` / `_Extension_Door`) → `infoUpdated`; `getAirQualityMeasureValue` → `notifyAirQualityMeasureValueChange`; `requestPrepareEcuSwString` → `ecuSwStringReady` |
| `QIVI(Q)CIFCarConfiguration` | `getVinString` (**VIN**), `carType`, `driveMode`, `hardware`, `tire`, `seat`, `light`, `lock`, `sensor`, `telematic`, `frontModule`/`rearModule`, `drivingAssist`, `trafficInfo`, `operateRestricted`, `driverDistraction`, `carConfigDataReady` |
| `QIVI(Q)CIFCarStatus` | `requestADASInformation` → `notifyADASInformation`; route/destination/itinerary/current-position/arrival notifications |
| `QVICIFLocation` / `QIVILocation` | `RequestGNSSData`, position event callbacks |
| `QVICIFLocale` | units: speed, fuel consumption, pressure, temperature |
| `QIVIPersonalSettings` | speed-alert settings, profile status |

The Qt API has **no fuel level / odometer / RPM getters** [analysis] — the supported app surface is narrower than what VF processes internally.

## 4. The RPM claim and PhysicalMemory.dll {#rpm-claim}

**Claim investigated:** "PhysicalMemory.dll had engine RPM" (community report). **Verdict: not as stated — RPM is not an IHU signal; the DLL is a raw physical-memory window that could surface anything in RAM** [analysis].

`PhysicalMemory.dll` is a kernel stream driver, 15 functions total, zero vehicle strings. Interface [analysis: IDA]:

| `IOControl` code | Behavior |
|---|---|
| 1 | map physical page range into caller (`MapRegisterExInternal`: `VirtualAllocEx` + `VirtualCopyEx`, caller via `GetCallerProcess`) |
| 2 | unmap |
| 3 | map with byte offset/size (`PAGE_READWRITE`, uncached) |
| 4–6 | unmap/variant mappings incl. a second entry via an obfuscated coredll pointer |

**No address filtering, no credentials, no per-process restriction on any path.** Established users: `GraphicsLib.dll` (maps the "HMIManager UGM"/"Navi UGM" physical graphics buffers), `DTDVideoRenderer.dll`, `NStandardLib::NExtendedMemory` (via sibling `PhysicalMemory2.dll`) [analysis: string + import evidence].

Search evidence for RPM [analysis, 2026-12-28]: no `RPM`/`EngineSpeed`/`tachometer` signal string in any of the 407 ROM modules, the VF catalog, the APS API, or the Qt API; the single literal `RPM` hit (`shm.dll`) is the audio file `REC_RPMIC_OUT.pcm` — false positive. **Conclusion (revised 2026-12-29 — see Retractions):** RPM *does* reach the head unit — but only as far as the **SH core**, on the VCPU→SH link, and never into M-CPU software. Community measurement [community]: the VCPU sends RPM to the SH core inside a **35-byte message, bytes 5–6 little-endian, ÷2**; 912 samples matched OBD-II typically within ±2 RPM. Our static side corroborates the pathway: the SH-4 firmware banks were located in the eMMC tail (`0x166000000`/`0x167000000` — [hardware & storage](hardware-storage.md)), and the VCPU feeds the core (UART/CPUCOM mailbox `CPM1:`, [cpucom](modules/cpucom.md)). The original "not in the unit at all" reading applied to the **M-CPU API surface**, which stands: no RPM getter exists in VF/APS/QIVI. Anyone reporting RPM via `PhysicalMemory.dll` was reading the SH-side message flow or SH work buffers out of RAM — now a *specific, reproducible target* (decode the 35-byte VCPU messages in the SH banks), though still fragile per firmware. Added corroboration 2026-12-29: the community's live-observed message table — 224 IDs incl. 88 watched arriving on a real car — contains **no RPM-shaped message for any M-CPU process** ([community message table](#community-message-table)).

Related: [Security](security.md#process-level-access), and the module report will land in W3.

## 5. The message table (community) — cross-verified {#community-message-table}

**Source: [Enzo-Amorim/sensus-apps — `docs/ihu32-messages.csv`](https://github.com/Enzo-Amorim/sensus-apps/blob/main/docs/ihu32-messages.csv)** (MIT, Dec 2026): **224 messages** with 4-hex-digit IDs, byte layouts, value semantics, receiver process, and per-row provenance — "read in code" vs **88 rows observed live in the author's car**. This is the message plane W3 predicted: numeric IDs dispatched to M-CPU processes. ID-plane clarification 2026-12-30: on the M-CPU bus every sub-CPU message shares one NEvent type (id 80, `NSubCpuHandler`) and the per-message identity is a 28-byte wire header dword ([framing](modules/NDeviceLib.md#sub-cpu-message-framing-2026-12-30)); these 4-hex IDs describe that header/CAN plane — not the NEvent id space, which is separately catalogued in [NSystemInfoLib](modules/NSystemInfoLib.md) ([NDeviceLib](modules/NDeviceLib.md)).

**Cross-verification against our dump (2026-12-29) [analysis]:** 161 of 208 named rows appear **verbatim as strings in `VehicleFunction.exe`**; every one of the 47 non-matches is a row the table itself assigns to *another* receiver (Navi's 12xx sensor block, camera/PAS 53xx/54xx, QtArbiter tiles…) — each receiver dispatches under its own class names, exactly as our import graph says. 121 of our 141 `VF*Handler` classes have a table row; the uncovered set is internal `*Timer` state machines (not messages) plus `VehicleIdentificationNumber`. **Verdict: high confidence; treat as the reference decode table.**

**Confirms (hardening earlier findings):**

- **Fuel level — CLOSED.** `AE99 FuelLevelIndication` is a **flag (0/1), "NOT a level"** — no fuel-percentage message exists anywhere. The gauge % stays cluster-side; the best IHU-visible proxy is `B38E DistanceToEmpty` (range, → QtArbiter+Navi). Consistent with the APS finding: no fuel-level setter, because no fuel-level *data* arrives.
- **RPM — third corroboration:** zero RPM rows across the catalog *including the 88 live-watched* — nothing RPM-shaped dispatches to any M-CPU process ([verdict](#rpm-claim)).

**New reach the table opens (beyond our VF-centric view)** [community: sensus-apps]:

| Signal | ID · encoding | Receiver |
|---|---|---|
| Wheel pulses / yaw gyro / **steering angle** (multi-sample blocks) | `1204` / `120A` / `120E` | **Navi** — raw dynamics on the M-CPU! |
| Odometer | `AD94 TotalDistance` 3 B LE, km | DLNA process |
| Speed | `A985` BE raw×391/100000 m/s; `B389` 0.1 km/h + unit byte (screen-lock) | VF,HMI / HMI,Navi |
| Engine oil **level** | `AF8B` raw ÷ 2, cap 120, % | VF |
| Tire pressure per wheel | `AE86–89` ×2.5 kPa + state byte | QtArbiter+VF |
| Car clock (settable semantics) | `A288` y/m/d/h/min/s + flag | QtArbiter+VF |
| Doors locked | `AD93` state + cause byte | VF |
| Windows / sunroof / air quality | `A395` (byte per window) / `A396` / `A397` (7 B packed) | QtArbiter |

Several IDs are deliberately left unnamed by the author — the table is honest about its unknowns, and bands `96xx/C4xx/D8xx/DBxx` hold remaining mysteries.

**For homebrew:** the runtime EventID logger ([procedure below](#runtime-test-procedure-pending-car-trip)) now has a decoder ring — subscribe (no ACL), log `(id, bytes)`, diff against the table; the 88 live-verified rows are the safest first targets. Open sub-question: confirm the IDs match `NSubCpuEvent` EventIDs 1:1 on the NEvent side (runtime).

## Runtime test procedure (pending car trip) {#runtime-test-procedure-pending-car-trip}

Two parts, one native test app (same delivery lane as SensusProbe — a WEC7 `.exe` from the store/native channel), one trip, one USB stick. The stick-on-mount pattern from SensusProbe (copy logs to every `\UH*` mount every few seconds) is the proven capture channel.

**Part A — APS region dumper (validates [aps-layout](modules/aps-layout.md), finds computed-index fields):**

1. `CreateFileMappingW(INVALID_HANDLE_VALUE, …)` on `APS_SharedMemMemory`, `APS_SharedMemMemoryUserData`, `APS_SharedMemMemoryProfileData` (+ `…Sub`); read the 4-byte size header; snapshot each payload to a ring file on the stick, every ~5 s.
2. Drive normally ~20 min: consumption fields should tick, tire-pressure bytes should drift warm, speed/distance mirrors move — correlate against the cluster and diff snapshots for *unmapped* bytes that change (that's where the 1,299 unrecovered accessors live).
3. Read `0x10C6`-region tire pressures vs. the car's TPMS screen (live vs. last-calibrated → OQ5).

**Part B — `NSubCpuEvent` EventID logger (the fuel-level hunt):**

1. Link `NDeviceLib.dll`; register an `NSubCpuEventCallback`, log `EventID` + packed payload + timestamp (also capture `NSubCpuHandlerProxy::UnKnown EventID` output).
2. **Refuel with ignition on** (or watch the gauge drop across the trip): the fuel-level changes must appear as some EventID's payload — byte-compare pre/post-refuel payloads to pin it (expect 0–100 % or 0.5 %/L steps like the community RPM encoding).
3. Diff captured `(id, payload)` against the [community message table](#community-message-table) — confirm IDs map 1:1; log anything unnamed as a new discovery.

Output feeds: layout page corrections, EventID↔signal table (OQ3), fuel-level answer (OQ1). *(runtime — one trip; pair with the SensusProbe RF glance-check and PadLink VBF test, same outing.)*

## What homebrew can realistically read today

| Channel | Vehicle data | Gate |
|---|---|---|
| Qt (store apps) | VIN, config, tire pressure, doors, power mode, ADAS state, GNSS, route | none — official API |
| APS shared memory (native) | config block incl. fuel *type*/tank volume (offsets: [layout](modules/aps-layout.md)), consumption/tire/VIN mirrors, units | knows region name; no ACL — read-only etiquette; 46 % of fields mapped statically, rest via trip dump |
| IPI bus events | 224 known message IDs with byte layouts — speed, tire pressures, oil level, clock, doors, windows, range; **no fuel level, no RPM** ([table](#community-message-table)) | subscribe via NEvent, no ACL; community decode table covers most IDs [analysis + community] |
| `PhysicalMemory.dll` | everything in RAM, incl. mailboxes | nothing — deliberately not recommended |

## Open questions (feeds backlog)

1. **RESOLVED 2026-12-29:** live fuel level does **not** exist on the IHU — APS has no field (setter census) and `AE99 FuelLevelIndication` is a flag, "NOT a level" ([community table](#community-message-table)). Use `B38E DistanceToEmpty` (range) as the proxy.
2. APS layouts: [generated](modules/aps-layout.md) for 1,130 accessors; remaining 1,299 via trip-dump correlation.
3. Message-ID catalog: **community-published + statically cross-verified** ([table](#community-message-table)); remaining: confirm IDs == `NSubCpuEvent` EventIDs 1:1 (runtime logger), decode the table's unnamed IDs.
4. Odometer: `AD94 TotalDistance` **exists** (3 B LE km) — but its receiver is the DLNA process; is there an app-facing mirror? (runtime check alongside APS dump.)
5. Tire pressure values in APS: live or last-calibrated? (runtime check; `AE86–89` shows live values do arrive at QtArbiter+VF.)
6. **VIN delivery path:** the `VehicleIdentificationNumber` VF handler has **no message-table row**, yet VF writes `SetVINCurrent` to APS — VIN likely rides a config/user-data message among the table's unnamed IDs (or an early-boot exchange). Worth an IDA pass on the handler.

## Retractions (the record demands these)

- 2026-12-29 — "RPM remains CAN-local to the cluster; the IHU receives the documented subset only" → **too strong**: community measurement (912 readings vs OBD-II, ±2 RPM) shows RPM reaches the head unit's **SH core** from the VCPU in a 35-byte message (bytes 5–6 LE ÷2). The claim survives only for the **M-CPU API surface** (VF/APS/QIVI remain RPM-free). SH firmware located in-dump, enabling direct verification of the message table (backlog 6d).
