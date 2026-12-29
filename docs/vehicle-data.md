# Vehicle Data Plane

Evidence base: IHU 3.2 dump; static study 2026-12-28 (string sweeps across all 411 RAMIMAGE modules, PE import/export analysis, IDA on `PhysicalMemory.dll`). **Status: solid seed — interface-level proven; byte-level layouts pending wave W3.**

**Question this page answers:** *which car information (fuel level, tire pressure, VIN, …) is accessible from the head unit, through what, and what is not there at all?*

## Pipeline

```mermaid
flowchart LR
    CAN[(CAN / vehicle)] --> SHC[SH-core<br/>decode + gateway]
    SHC -->|ICCom mailbox| ICC[iccom_if.dll / shm.dll]
    ICC --> IPI[IPI events / NEvent bus]
    IPI --> VF[VehicleFunction.exe<br/>~140 VF signal handlers]
    VF -->|APS_SharedMem* regions| APS[AppSettingLib.dll<br/>2,429 accessors]
    VF --> CIF[QtVictoriaIF.dll + IVIExtension.dll<br/>QVICIF / QIVI Qt API]
    VF -->|IPI Notify events| PEER[Navi / HMIManager / Telematics]
    APS & CIF --> APP[3rd-party apps]
```

CAN is **not** decoded on the M-CPU — no CAN stack exists in ROM; signals arrive pre-decoded from the SH core as events with numeric IDs [analysis]. `VehicleFunction.exe` (boot group g2) is the hub.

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

**Fuel level specifically:** VF processes it (indication + warning handlers) and Navi receives `IPI_Navi::NotifyLowFuel`, but the APS accessor set exposes **consumption and configuration, not a live gauge percentage** — the gauge value likely lives in an unlabeled region/field or event payload [inferred]. Locating it is the top W3 item; runtime test: open the three regions and correlate with the gauge → [open questions](open-questions.md).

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

Search evidence for RPM [analysis, 2026-12-28]: no `RPM`/`EngineSpeed`/`tachometer` signal string in any of the 407 ROM modules, the VF catalog, the APS API, or the Qt API; the single literal `RPM` hit (`shm.dll`) is the audio file `REC_RPMIC_OUT.pcm` — false positive. Conclusion: RPM remains CAN-local to the cluster (DIM); the IHU receives the documented subset only. Anyone reporting RPM through `PhysicalMemory.dll` mapped raw RAM — W2 names the exact candidates: the **CpuCom (`CPM1:`) shared buffers / ICCom mailboxes** ([cpucom](modules/cpucom.md), [iccom_if](modules/iccom_if.md)) and the SH-core firmware blob **`SH.bin`** (see [open questions](open-questions.md)) — possible, but invisible to any supported API and fragile per firmware [inferred].

Related: [Security](security.md#process-level-access), and the module dossier will land in W3.

## What homebrew can realistically read today

| Channel | Vehicle data | Gate |
|---|---|---|
| Qt (store apps) | VIN, config, tire pressure, doors, power mode, ADAS state, GNSS, route | none — official API |
| APS shared memory (native) | config + consumption/tire values + units (live layouts TBD) | knows region name; no ACL — but read-only etiquette, unknown struct layouts |
| IPI bus events | whatever events you subscribe to (e.g. low fuel) | process not whitelisted for FDB only; IPI/NEvent lanes ungated [analysis] |
| `PhysicalMemory.dll` | everything in RAM, incl. mailboxes | nothing — deliberately not recommended |

## Open questions (feeds backlog)

1. Live fuel-level offset: dump `APS_SharedMem*` regions at runtime, correlate with gauge.
2. APS region binary layout documentation (struct recovery).
3. VF→IPI numeric signal ID mapping; iccom message catalog (with W2).
4. Is odometer/distance-travelled exposed anywhere app-facing? (`DistanceTravelled` handler exists upstream.)
5. Tire pressure values in APS: live or last-calibrated? (runtime check.)
