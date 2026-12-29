# Diagnostics & Updates

Evidence base: IHU 3.2 dump study + community update-chain research. **Status: stub — wave W7.**

## Diag.exe & the IPI_Diag surface

`Diag.exe` is the on-unit diagnostics service (its `NANDMemoryMap` gives the 35-region NAND view — see [Hardware & Storage](hardware-storage.md)). Over IPI, `IPI_Diag*` exposes: `IPI_DiagUdsEvent` / `IPI_DiagResponseUdsEvent` (**UDS passthrough**), `IPI_DiagDtcClearEvent`, `IPI_DiagGetSoftWareVersionEvent`, screenshot/log collection (`WriteScreenShotLog`, `GetScreenShotLog`), service history R/W (`ServiceHistoryRead/WriteIHU`), sensor recording (`Start/StopSensorRecord`), plus `DiagReply/RequestDiagCommandFrom<every app domain>` plumbing [analysis: IPILib exports].

Field-usable log export: `ScreenShots_log` ring incl. ERROR/Exception logs and process lists (harvested via SensusProbe) [field; community: aoihu `research-ihu-log-export.md`].

## Update chain (current understanding)

```mermaid
flowchart LR
    SPA[(SPA cloud via OTAManager, WSCF ssl=0)] --> DIAG
    USB[USB stick 'Gracenote' VBF] --> DIAG[Diag.exe UISwdl_OTA: parse + WriteBin_SDMemory]
    DOIP[DoIP/UDS flasher] --> UGW[UGW.exe K2L gateway: RequestUds/TransferData] -->|IPI| DIAG
    DIAG -->|DSK0: / DSK2: writes| BANK[RAMIMAGE A/B, SWDL, APPIMAGE, SH Core, NAVI]
    BANK -->|SetDownloadBootArea — NOR selector| OS[next boot]
```
VBF container + codecs: [App Platform](app-platform.md#install-channels-proven); SWDL frame protocol: [Boot & OS](boot-os.md#swdl-frames). Community reports UDS-at-CAN-ID `0x1201` with 0x27 security access for VBF flash [community: aoihu `updates/vbf-ihu-install.md`].

**RESOLVED 2026-12-29 (W4):** the SWDL frame writer is **`Diag.exe`** itself — `UISwdl_OTA` receives `NotifyInstall@IPI_Diag` from the `OTAManager.exe` arbiter, parses the VBF (CRC-16 blocks + CRC32 manifest + SW-compat fields), and writes via `WriteBin_SDMemory` to `DSK0:`/`DSK2:`, flipping banks through the NOR boot selector. Full traced chain + proven-negative signature verdict: **[Store & install chain](store-install-chain.md)**.

## Recovery

SWDL/SWDL2 banks hold the recovery kernels; entry via NOR boot selector. **Open:** recovery entry procedure beyond bank selection.

## Open questions

1. **RESOLVED 2026-12-29:** SWDL writer = `Diag.exe` (both banks), arbiter = `OTAManager.exe`, workshop/remote UDS relay = `UGW.exe` → [store & install chain](store-install-chain.md). Residual: `SECURITY.DEF`/DOFLASH menu-file semantics (workshop-side); UDS-0x27 seed/key algorithm for `NBP_SWDLKEY_V100` (bench, do not publish keys).
2. Can homebrew invoke `IPI_DiagUdsEvent` (gates?), and to which ECUs?
3. Service-history format (genuinely interesting for a car-health app).
4. Sensor-record contents (`IPI_DiagReplyStartSensorRecordEvent`).
