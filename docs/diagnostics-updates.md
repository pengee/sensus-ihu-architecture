# Diagnostics & Updates

Evidence base: IHU 3.2 dump study + community update-chain research. **Status: stub — wave W7.**

## Diag.exe & the IPI_Diag surface

`Diag.exe` is the on-unit diagnostics service (its `NANDMemoryMap` gives the 35-region NAND view — see [Hardware & Storage](hardware-storage.md)). Over IPI, `IPI_Diag*` exposes: `IPI_DiagUdsEvent` / `IPI_DiagResponseUdsEvent` (**UDS passthrough**), `IPI_DiagDtcClearEvent`, `IPI_DiagGetSoftWareVersionEvent`, screenshot/log collection (`WriteScreenShotLog`, `GetScreenShotLog`), service history R/W (`ServiceHistoryRead/WriteIHU`), sensor recording (`Start/StopSensorRecord`), plus `DiagReply/RequestDiagCommandFrom<every app domain>` plumbing [analysis: IPILib exports].

Field-usable log export: `ScreenShots_log` ring incl. ERROR/Exception logs and process lists (harvested via SensusProbe) [field; community: aoihu `research-ihu-log-export.md`].

## Update chain (current understanding)

```mermaid
flowchart LR
    SRV[(OTA / telematics UGW)] --> SWDL
    USB[USB stick 'Gracenote' VBF] --> AUL[AppLoader/Startup]
    DOIP[DoIP/UDS flasher] --> SWDL[SWDL frame writer]
    SWDL -->|0x400000 LZ4 slots| BANK[RAMIMAGE A/B in eMMC tail]
    BANK -->|NOR boot selector| OS[next boot]
```
VBF container + codecs: [App Platform](app-platform.md#install-channels-proven); SWDL frame protocol: [Boot & OS](boot-os.md#swdl-frames). Community reports UDS-at-CAN-ID `0x1201` with 0x27 security access for VBF flash [community: aoihu `updates/vbf-ihu-install.md`].

**Open:** who writes SWDL frames on-device (the writer is unidentified — top diagnostic question).

## Recovery

SWDL/SWDL2 banks hold the recovery kernels; entry via NOR boot selector. **Open:** recovery entry procedure beyond bank selection.

## Open questions

1. SWDL writer identity & trigger.
2. Can homebrew invoke `IPI_DiagUdsEvent` (gates?), and to which ECUs?
3. Service-history format (genuinely interesting for a car-health app).
4. Sensor-record contents (`IPI_DiagReplyStartSensorRecordEvent`).
