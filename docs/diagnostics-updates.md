# Diagnostics & Updates

Evidence base: IHU 3.2 dump study (W4 install-chain pass + W7 diagnostics pass, 2026-12-29 — both `Diag.exe` builds, `UGW.exe` × 3 trees, `Navi_Main.dll`, import/RTTI/string censuses) + community update-chain research. **Status: analyzed — the process-level pages are [modules/Diag.md](modules/Diag.md) and [store-install-chain.md](store-install-chain.md); this page is the plane-level map.**

## TL;DR

`Diag.exe` is simultaneously the IHU's **virtual ECU** (~290 UDS-style handlers answering requests relayed in from the K2L gateway `UGW.exe`), the **flash executor**, the **fan-out hub** of a 14-domain internal diag-command bus, and the **workshop data terminal** (screenshots, mass log export, service history, sensor records, DTCs). **Any process on the unit can post diag/UDS requests — there is no caller identity check anywhere in the path; the gate model is a per-service UDS session state machine (0x10) inside Diag, plus 0x27-style security access enforced upstream (K2L edge/VCPU), not in APL userland.** The update chain — arbiter `OTAManager.exe`, executor `Diag.exe`, CRC-only integrity, proven-negative signature verdict — is fully traced in [store-install-chain.md](store-install-chain.md); this page doesn't re-derive it.

## Diagnostic topology

```mermaid
flowchart LR
    subgraph EXT["Outside HU"]
        TOOL[Workshop tool 198.18.34.1 / VIDA]
        VCM["VCM 198.18.32.1<br/>J2534 / DoIP TCP 13400"]
        REM["Remote diag<br/>TELEM RequestRemoteDiagnostics"]
    end
    subgraph IHU["M-CPU (WEC)"]
        UGW[UGW.exe K2L gateway<br/>RequestUds / TransferData / Security Unlock-recovery]
        DIAG["Diag.exe<br/>virtual ECU + executor + hub"]
        APPS["14 app domains<br/>DIM, WLAN, BT, Tel, Navi, AA, HMI, …"]
        NAVI[Navi_Main.dll sensor-record writer]
        SH["SH core / VCPU<br/>CAN + 0x27 enforcement — not in dump"]
    end
    VCM <-->|K2L over TCP, UGW is client| UGW
    REM -.->|TEM commands| UGW
    UGW <-->|"IPI_DiagUdsEvent → IPI_DiagResponseUdsEvent"| DIAG
    DIAG <-->|"RequestDiagCommandTo... / ReplyDiagCommandFrom..."| APPS
    DIAG -->|StartSensorRecord path| NAVI
    DIAG -->|raw writes DSK0:/DSK2: + NOR selector| FLASH[(eMMC banks)]
    DIAG -->|log/screenshot streams| TOOL
    DIAG -.->|DiagControl / SubCpu lanes via NDeviceLib| SH
```

## UDS into the HU (inbound lane + gate model)

Proven statically end to end — details, offsets and test spec: [modules/Diag.md §UDS lane](modules/Diag.md#uds-lane-answers-oq26).

1. **Ingress** is always `UGW.exe`, the K2L (K-line-to-LAN) gateway: a TCP **client** to its "edge node" on the car net; the `CommFW` allowlist pins **TCP 13400 to VCM** ([Connectivity §firewall reality](connectivity.md#firewall-reality)), and the community's flash lane CAN-ID `0x1201` arrives through the VCM into this socket [community: venraij/aoihu `updates/vbf-ihu-install.md`; cross-check with [vcm-simulator](https://github.com/sls13n/vcm-simulator)]. APL UGW relays `RequestUds`/responses only; the recovery-bank UGW adds the full flash protocol (`TransferData`, `SetCompressFlag`, `InitBlockSequenceCounter`, `Security Unlock/Lock`, dummy `TesterPresent`, system reset).
2. **Diag dispatches by service**, not by caller: `OnIPI_DiagUdsEvent` → `op_type` → one of ~290 `UIDiagService_*` handlers (sessions `10 01/02/03`, ReadDID `22 433D…8027…EE00–EFC2`, WriteDID `2E …`, IOControl `2F DB0xx`, routines `31 01/02/03 × DC00–DC1C`). Gating strings: `Not extendedDiagnosticSession (SessionType=%d)` / `Not defaultSession` — **session state is the only per-service gate; no PID/identity check exists** [analysis: both Diag builds].
3. **ECU scope behind the passthrough: the IHU itself** (virtual ECU table) **plus the 14 app domains** — no APL-userland path forwards UDS to other vehicle ECUs; the CAN-side `0x1201` lane terminates at the VCM and at the IHU. The recovery bank additionally implements the download services `34/36/37` itself (`UI_SwdlControl`).
4. **0x27 seed/key enforcement is not in dumped userland** (neither Diag build nor any UGW copy computes seed→key; the `Security Unlock` command exists only as a K2L protocol verb in the recovery gateway, routed toward `VCPU`/edge). Seed-key material itself: **not touched here — values unpublishable**; the only on-device artifact is the audit record `NBP_SWDLKEY_V100` that Diag reads back for charts/FIM (see [modules/Diag.md §audit](modules/Diag.md#workshop-data-surface-screenshots-dtcs-logs-audit)).

## Internal diag fan-out

`Diag.exe` pushes `RequestDiagCommandTo<domain>` (target id + payload) into **AndroidAuto, BT, Browser, Comm, DIM, DiPO, Hmi, MapUpdate, Msg, Navi, Tel, Telematics, VFunc, WLAN**; each domain process imports its matching `ReplyDiagCommandFrom<domain>` responder (17 responder binaries mapped in [modules/Diag.md](modules/Diag.md)); `OTAManager` and `UGW` additionally subscribe the subset (`ChangeSide`, sensor-record, five `Reply…` types). This is how a single workshop tool reaches every subsystem through one IPI leg — and it is equally open to any local process.

## Service history & sensor records

- **Service history** (`IPI_DiagServiceHistoryRead/WriteIHU`, driven by FIM): records are per-event **odometer × service-code** octets `ct1…ct8` (+ `routing_delay_timer`, most-recent/original odometer pair) in the NVM backup-area store (`NBP_*` fabric) — exactly the shape a car-health app wants; item name/record layout still open [analysis: [modules/Diag.md §service history](modules/Diag.md#service-history-answers-oq27)].
- **Sensor record** = workshop routine `31 01/02 DC0C` → Diag tells **Navi** to snapshot sensor data to a tool-supplied `FilePath` — on the accelerometer/gyro fabric that [NEventWatcher](modules/NEventWatcher.md) produces (`NSensor*`, `LS_SNSR.LOG`/`LS_SNI.DAT`). Diag can also *simulate* gyro output for bench tests. Record format needs one captured file [analysis: [modules/Diag.md §sensor record](modules/Diag.md#sensor-record-answers-oq28)].
- **DTCs:** Diag holds the IHU's own subsystem DTCs (camera/BT/display/USB-OC/…), names resolved from `DTC_list.txt` (`APL\RES`, absent in the dump listing — runtime provisioning), vehicle-side DTCs proxied from the VCC (`VccDtcInfo` charts), cleared locally + via FIM; FIM uploads `DtcInfo` to the backend.

## Log & screenshot export (field path)

`Diag.exe` runs a five-thread screenshot/log subsystem (`Diag_ScreenShotLog_1st…5th`, `Diag_MassExportOfLogFiles`), streams named lanes (`EVENT/HU/SERIAL_LOG_SND`) over TCP to the workshop tool at **198.18.34.1** (same tool address as the [HFDebugIF](modules/apl-imports.md) debug-audio socket), and writes the `ScreenShots_log` ring incl. ERROR/Exception logs and process lists — harvested in the field via SensusProbe ([community: venraij/aoihu `research-ihu-log-export.md`](https://github.com/venraij/aoihu)) — gated by `NSYS_DIAG_LOG_MODE` and the debug-function config flag. Routine `31 01 DC08` dumps a screenshot straight to mounted media.

## Remote diagnostics

TELEM/TEM server commands `RequestRemoteDiagnostics` / `AbortRemoteDiagnostics` + `RemoteDiagnosticLink/Info` and the J2534 session state live on the modem command bus ([Connectivity §telematics](connectivity.md#telematics)); the actual UDS transport for remote sessions is the same VCM→K2L→`UGW`→`IPI_Diag` lane as the workshop one — remote access therefore inherits the *gateway-side* security posture (VCM/edge + 0x27 upstream), not anything in Diag.

## Update chain (don't re-derive)

Authoritative trace: **[store-install-chain.md](store-install-chain.md)** — arbiter `OTAManager.exe`; executor `Diag.exe` (`UISwdl_OTA`: VBF field parse, CRC-16 blocks + CRC32 manifest, `WriteBin_SDMemory` to `DSK0:`/`DSK2:` over the [16 named NAND regions](hardware-storage.md#nand-memory-map-diagexe-view), bank flip via `SetDownloadBootArea`/NOR selector); integrity **CRC-only, signature verdict proven negative** for every reachable install path; workshop/remote lane = UDS `0x34/36/37` through `UGW`. Frame format: [Boot & OS §SWDL frames](boot-os.md#swdl-frames). Community deployment practice: [OpenIHU](https://github.com/x119/OpenIHU) `deployment.md`; VBF packing in the community tools tree.

**Recovery:** SWDL/SWDL2 banks boot the *programming-mode* Diag (1.4 MB build — 46 services incl. `34/36/37`, own media-flash engine, `SwCompatibleCheck` linked, no workshop-hub classes) with `HMIManager` + full-K2L `UGW` ([modules/Diag.md §twin](modules/Diag.md#recovery-bank-twin-outswdlmodulesdiagexe-14-mb)). **Entry procedure beyond NOR bank selection: still open** — no bootmenu trigger string found; needs a capture during a real recovery session.

## Homebrew reachability (static verdict)

- **Yes — a homebrew native app can post diag/UDS.** Link `IPILib` + the bus libs (same route as every OEM peer), call `IPI_Diag::RequestUds` or post `IPI_DiagUdsEvent`/`RequestDiagCommandTo*`: the IPI/NEvent transport has **no ACL** ([Security §process-level access](security.md#process-level-access)) and Diag checks **no caller identity** — only the per-service session state ([modules/Diag.md](modules/Diag.md)). Subscribing replies is likewise open.
- **What is gated in practice:** session-state `ExclusionCheck`s; programming-session entry takes an NVM lock and fires user-visible telops; the flash download lane exists only in the recovery bank (where no third-party app runs); network ingress rides VCM/K2L security (0x27) upstream; CommFW may shape the TCP lanes *(runtime-unproven, [bfe](modules/bfe.md))*.
- Etiquette: read-only DIDs and passive subscriptions are the sane first tier; `2E*` writes / `31` routines / session changes on a live unit are dealer territory.

## Open questions

1. **RESOLVED 2026-12-29 (W7):** OQ26 (homebrew reachability + ECU scope) → any process can post; scope = IHU virtual ECU + app domains; download lane recovery-only → [modules/Diag.md §UDS lane](modules/Diag.md#uds-lane-answers-oq26). Residual: 0x27 enforcement point *(runtime)*.
2. **RESOLVED 2026-12-29 (W7):** OQ27 (service-history format) → `ct1–8` odometer/service-code records in NVM backup area → [modules/Diag.md §service history](modules/Diag.md#service-history-answers-oq27). Residual: exact item name + record header.
3. **RESOLVED 2026-12-29 (W7):** OQ28 (sensor-record contents) → Navi file-path snapshot export on the `NSensor*` fabric, driven by routine `DC0C` → [modules/Diag.md §sensor record](modules/Diag.md#sensor-record-answers-oq28). Residual: file format.
4. EtherCtrl/serial lane ports + frame format (tool side `198.18.34.1`; HU side unnamed) — capture trip.
5. `SECURITY.DEF`/[AUTOMENU] shipping tool + AUTOMENU trigger — workshop-capture trip; signature verdict itself closed (presence/length only + CRC) [store chain §signature verdict](store-install-chain.md#signature-verdict-proven-negative-within-dump-reach).
6. Recovery-entry procedure beyond NOR bank selection.

## Evidence log (dated, append-only)

- 2026-12-29 — W7: all W4 stub claims re-verified and the four backlog items answered; primary evidence moved to [modules/Diag.md](modules/Diag.md) (import/RTTI/string census of both `Diag.exe` builds + `UGW.exe` copies; dump-wide `IPI_Diag*Uds*` symbol scan; `ReplyDiagCommandFrom*` responder map; Navi-side sensor-record handler). UGW security posture sharpened vs W4: APL UGW has *no* security commands (W4's `Security Unlock/Lock` quotes live in the recovery-bank UGW). DoIP-13400 pin cross-read from the CommFW permit list confirms the ingress socket class.
