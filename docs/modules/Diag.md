# Module report: `Diag.exe` (diagnostics master · SWDL executor · workshop hub)

**Status:** analyzed (W7 pass — PE import/RTTI/string census of **both builds**; IDA not required)
**Buckets:** system-services — **Present in:** APL `\SD2\APL` ☑ (6.1 MB build) / SWDL + SWDL2 recovery banks ☑ (**different**, 1.4 MB build) / RAMIMAGE ☐
**Evidence base:** IHU 3.2 — APL copy `fatout\Diag.exe` 6,148,096 B · sha256 prefix `2e5597298c85` · link time 2020-01-27; recovery-bank copy `out\SWDL\modules\Diag.exe` 1,434,112 B · sha256 `0e377470305b` · link time 2018-12-11 (~14 months older build). ASCII + UTF-16LE string sweeps (22,547 / 4,069 lines with file offsets), manual PE import-directory parse (both PEs store the import dir where pefile's auto-pass misses it), RTTI `.?AV` class census (759 vs 284 unique classes), and a dump-wide raw scan for the `IPI_Diag*Uds*` symbols 2026-12-29. Cross-ref: [store chain §executor](../store-install-chain.md#the-executor-swdl-frame-writer-diagexe-proven-answers-open-question-11), [IPI catalog §DIAG](ipi-event-catalog.md#diag), [NEventWatcher](NEventWatcher.md), [APL imports](apl-imports.md), [Connectivity §telematics](../connectivity.md#telematics).

## Role

`Diag.exe` is the single process where the vehicle's diagnostic plane and the unit's update plane meet. Five functional lanes, each proven below: **(1)** a *virtual ECU* — a compiled service table of ~290 UDS-style handlers (sessions, ~120 DIDs, IO-control, routines) that answer `IPI_DiagUdsEvent` requests arriving from the K2L gateway; **(2)** the [SWDL frame writer / flash executor](../store-install-chain.md#the-executor-swdl-frame-writer-diagexe-proven-answers-open-question-11) (OTA lane in the APL build; the full media flasher + `0x34/36/37` download lane live in the recovery build); **(3)** the *fan-out hub* of the internal diag-command bus — it issues `RequestDiagCommandTo<domain>` into 14 app domains and collects `ReplyDiagCommandFrom<domain>`; **(4)** the workshop data terminal — engineering-mode charts (`UIEngMode_*`, 129 chart classes), screenshot + mass-log collection, serial/Ethernet log streaming to the tool PC (`198.18.34.1`), DTC read/clear, service-history records, sensor-record control; **(5)** the flash-descriptor parser owner — the `SECURITY.DEF` / `[DOFLASH]` / `[AUTOMENU]` menu-file grammar lives here (§Menu-file parser).

## Interface (as linked)

Imports (manual PE parse; counts = imported names) [analysis: import directory dump]:

| DLL | APL build | recovery build | What it buys |
|---|---:|---:|---|
| `IPILib.dll` | 172 | 64 | IPI domains: `IPI_Diag` ExtIF + both receivers, `IPI_Navi` (sensor record, GPS/route/ADAS), `IPI_HMIManager`, `IPI_FIM` (`setSwVersion/setSerialLogSetting/setHURecIndicator`), `IPI_OTAManager`, `IPI_FileCleaner`, `IPI_DataServer`, 14× `RequestDiagCommandTo*` |
| `NDeviceLib.dll` | 200 | 179 | `NDiagSystem::DiagControl{Sync,Async}`, `NSubCpuSystem::SendCmd`, `NSensorData::Get{GyroDataList,GPSData,GPSFlg}`, `NLOADINGINFO::GetBootArea/SetBootArea`, `NRmtCtlSystem` log rec/playback, `NMonitorSystem`, `NSystem` exception info |
| `AppSettingLib.dll` | 166 | 40 | APS shared-memory config: `GetEnableDTCLog`, `GetEnableSecurityLog`(+USB-transfer flags, max sizes), `GetEnableAPIX2Log`, `SetEnable*` twins |
| `UICommonLib.dll` | 109 | 109 | the UI service/operation framework every `UI*Service` class rides |
| `NStorageLib.dll` | 72 | 81 | `NBackupSystem::Lock` / `NBackupData::Open/Read/Write/Seek/Flush` + `OpenKey/GetKeySize` (NVM backup-area records) |
| `NStandardLib.dll` | 110 | 120 | threads, shared memory, `NFixedCyclicLogFile` |
| `WS2.dll` | 17 | 17 | `socket/bind/listen/accept/select/send/recv` — TCP server **and** client lanes |
| `AuditLogLib.dll` | 5 | 5 | `AuditLogClient` + `AUL_NVMAccesser::GetValue(AUL_{OTA,CERT,SIGN}_PARAMS)` — reads audit records |
| `InstallDataValidationLib.dll` | **—** | 3 | `SwCompatibleCheck` — **only the recovery build links the compat gate** ✔ |
| `FATUTIL.dll` | — | 1 | volume scan/format (partition-format lane) |
| others | `Logdef`2 `iphlpapi`1 `NEventBaseLib`15 `NSystemInfoLib`7 `GraphicsLib`3 `EBLib`8 `COREDLL`71 `SystemSettingLIB`7 | `NEventBaseLib`19 `NSystemInfoLib`4 `GraphicsLib`7 `EBLib`9 `COREDLL`84 `SystemSettingLIB`4 | logging, bus core, thread-info table |
| **total** | **16 DLLs / 965** | **18 DLLs / 749** | |

Exports: 20 `NIPodTList` template helpers — linker artifact like [NEventWatcher](NEventWatcher.md)'s; nobody imports the EXE.

## The virtual-ECU service table (APL build)

RTTI enumerates every implemented service as a class name = UDS service + sub-value hex [analysis: RTTI census, APL = 294 `UIDiagService*` classes incl. 4 infra]:

| Group | Members (as class suffixes) | Reading |
|---|---|---|
| Sessions | `1001` `1002` `1003` + `1081` `1082` `1083` | 0x10 DiagnosticSessionControl × default/programming/extended (+ mirrored `108x` variants). `ProgrammingSession` sets `SetLoadingFlag`, hides telop, runs a session-reset timer; **entering `1002`/`1082` takes `NBackupSystem::Lock`** (`0x36eea0`) |
| 0x22 ReadDID | `433D` `601B` `601C` `8024` `8027` `802B` `A000` `C003` `C005` `D941` + `EE00–EECB` + `EF90` `EFA1–EFC2` | the big `EE/EF` block is the workshop data plane (part numbers, SWDL-key info, sensor info, VCC node status, MB contact params, …) |
| 0x2E WriteDID | `433D` `601B` `601C` `8027` `C005` + `EE00–EEFC` subset | config writes; `228027`/`2E8027` = read/write the **Profile Menu** DID (`DiagGetProfileMenuReq` / `DiagSetProfileMenuReq`, `val=%d` logs `0x393f30`/`0x39ec50`) |
| 0x2F IOControl | `DB0000` `DB0003` `DB01` | output control (test actuation) |
| 0x31 Routine | `01/02/03 × 800B`, `× DC00–DC1C`, `204A` | `DC08` = screenshot to media (`WriteScreenShot … NFile::OpenFile … Media Full`), `DC0C` = sensor record, `DC17/DC18…` = calibration-ish checks; 01/02/03 = start/stop/results |

**Gating = UDS session state, per service, nothing else** — `ExclusionCheck` error strings name the rule: `Not extendedDiagnosticSession (SessionType=%d)` (routines `3101/3102DC17`) vs `Not defaultSession (SessionType=%d)` (`DC0A/DC0C/800B`) [analysis: 0x37c0e8–0x38f460]. There is **no 0x27 security-access class and no caller-identity check anywhere in the binary** — see §UDS lane.

DIDs that matter to homebrew: `22EEB0` reads part-number data via `DataManagerNBackupPartnum` (`CmdProcUds` strings `0x3d0628`); `EFBF`/`2EEFBF` read/write the **security-log enable flag** (`bSecurityLog = %d`, twin `0xe04c8`).

## UDS lane — answers OQ26

Full inbound chain, all legs proven statically:

```mermaid
sequenceDiagram
    participant T as Workshop tool / VCM J2534-DoIP
    participant U as UGW.exe (K2L gateway)
    participant D as Diag.exe
    participant X as app domains / Navi / media
    T->>U: K2L over TCP (car-net; edge node)
    U->>D: IPI_Diag::RequestUds → IPI_DiagUdsEvent (G id, PBE data)
    D->>D: OnIPI_DiagUdsEvent → op_type → UIDiagService_* instance
    D->>X: 0x31 routines / RequestDiagCommandTo... where applicable
    D-->>U: IPI_DiagExtIF::NotifyResponseUds → IPI_DiagResponseUdsEvent
    U-->>T: "UGW:ResponseUds" over K2L
```

- **Who posts the request:** only `UGW.exe` (APL + both banks) via `IPI_Diag::RequestUds(G, PBE)` + `SubscribeNotifyResponseUds` [analysis: UGW.exe import list 0x10e83/0x10eb4; dump-wide symbol scan]. UGW is a **TCP client** to its "edge node" (`+++ K2L failed connecting to edge node`, `socket edge node connected`) — the DoIP port 13400 the `CommFW` allowlist pins to VCM ([Connectivity §firewall](../connectivity.md#firewall-reality)); community flash lane CAN-ID `0x1201` → VCM → this socket ([community: venraij/aoihu `updates/vbf-ihu-install.md`]).
- **Who handles it:** `Diag.exe` is the only `OnIPI_DiagUdsEvent` implementer found (`APL Diag 0x3392d0/0x34dbe0`, recovery Diag `0xd45c0/0xd7f38`). Dispatch = size check → `op_type` → `CreateInstance/GetInstance` of the service class (`CreateInstance NG m_op_type=%d`); unknown ids rejected by whitelist (`unexpected command received. id=0x%02X`).
- **Outbound scope — proven:** requests are answered **by Diag itself (the IHU as virtual ECU)** and, for a few functions, fanned out to **app domains** (`RequestDiagCommandTo{AndroidAuto,BT,Browser,Comm,DIM,DiPO,Hmi,MapUpdate,Msg,Navi,Tel,Telematics,VFunc,WLAN}` — 14 static senders, `K target-id + buffer`). **No forwarding of UDS frames to vehicle ECUs exists in APL userland** — no DoIP client, no CAN send path in Diag; the CAN-facing termination of `0x1201` is the VCM + the IHU. `ReplyDiagCommandFrom*` responders map (every one imports its own reply sender): `AndroidAuto, DIM, WLAN, BT, Browser, CommManager, DLNA, DiPO, MapUpdate, Messaging, TEL, Telematics, HMIManager, Navi_Main.dll, VehicleFunction` (+ OTAManager/UGW subscribe the subset incl. `ChangeSide`/`SensorRecord` replies) [analysis: raw symbol scan across fatout + RAMIMAGE/SWDL module trees].
- **Download lane (0x34/36/37) is recovery-only:** the SWDL-bank Diag's `UI_SwdlControl` implements it over the same IPI event — `RequestDownload() RequestUds Error`, `OnIPI_DiagUdsEvent 0x34 SequenceNG now_state`, `TransferData Error from UGW`, `Event 0x37 m_P1crc16Val` (twin strings `0x1087c4–0x109200`), with `SslWaitUds_TimeOut1/2` timers and `DiBaInfo` records. The recovery `UGW.exe` twin is the full K2L gateway for it: `K2L Security Unlock` / `Security Lock` (`0x11788/0x117bc`), `TransferData`, `SetCompressFlag`, `InitBlockSequenceCounter`, `CloseSDMem`, `WriteSDM`, `DummyTesterPresent 7f 36/37` P2 timers, `Exec NSystem::Shutdown`/`sending System Reset request`, and routing to `SendToCSD`/`SendToVCPU` [analysis: SWDL UGW.exe strings 0x11444–0x15480].
- **Where the 0x27 seed/key actually gets verified: not in dumped userland.** Neither APL `UGW.exe` nor either `Diag.exe` contains seed-key logic; the unlock *command* terminates at the K2L edge/`VCPU` (SH-core) side — **inferred enforcement point** = recovery K2L lib (vintage string `Version from 2012-11-07`) + SH-core/edge node; APL userland only reads back the outcome (`NBP_SWDLKEY_V100`, §Audit). *Runtime spec below.*
- **Homebrew reachability: yes, statically.** Any process linking `IPILib` can call `IPI_Diag::RequestUds` or post the event — the bus is ACL-free at transport ([Security §process-level access](../security.md#process-level-access)), Diag checks no caller identity, and even `0x10 02` programming-session entry carries no auth step beyond the `NBackupSystem::Lock`. The practical brakes are: session-state `ExclusionCheck` per service, the workshop-visible telop on session change, and CommFW on the *network* side. *(runtime: post a benign `22EEB0` and watch for the ResponseUds + telop.)*

## Menu-file parser — closes OQ1 as far as static allows

The W4-located parser region (APL `0x481c78–0x4828b4`) is the error/grammar table of a **grammar-compiler-generated "Menu file" parser** — rule names survive verbatim: `unexpected symbol in Menu_file`, `Lang2module_line`, `snr_zgs_wc` / `snr_zgs_wc_bcd_tag`, `[AUTOMENU] expected`, `[VEBJOBS] expected`, `vebjobref expected`, `"SIGNATURE" expected`, `"CRC" expected`, `"SIZE" expected`, `hexadecimal_number`, `iso_name`, `lang_ascii`/`lang_uni_letter`, `end_of_logical_line` [analysis: APL 0x482718–0x4828c8]. The recovery build carries the same parser plus its lexer classes (`menu_fScanner`/`menu_fParser`, `CVBFMenu`, `CVBFMenuItem`, `CMenuFrame`) and the name `MENU.CDI` (twin `0x11c484`).

Extracted picture — this is a **workshop flash-media descriptor set**, parsed by `>>>SWDL<<<PARSER` (log tag, APL `0x478b78`):

- **Files:** `MENU.CDI`, `CONFIG.CDI`, `CD_INFO.CDI`/`CD_INF.CDI`, `SECURITY.DEF` (APL UTF-16 filenames `0x478f88–0x478fb8`). Consistency-checked against each other (`The CD-Name is inconsistent in …`).
- **Sections:** `[UPDATE]`, `[DOFLASH]`, `[AUTOMENU]`, `[VEBJOBS]` (APL `0x482210/0x48221c`; missing-section error `Missing section:[DOFLASH]`).
- **Entry grammar per module line:** target spec `snr_zgs_wc` = `HwSnrZgs`/`SwSnrZgs` with wildcard ("joker character") matching, plus attributes `Signature`, `CRC`, `SIZE` (uppercase tokens) and `Path-name`; multilingual menu text (`Lang2module_line`, `iso_name`, unicode letters). Duplicate/unmatched errors: `Multiple use of SwSnr/HwSnr`, `Wrong SwSnr`, `No defined modules found for HwSnr`, `Menu file found, but no section for HwSnr`, `No menus defined under the entry HwSnr` [analysis: APL 0x481c78–0x482138].
- **What the parser does with `Signature` — verdict (proven to the limit of statics):** the only Signature operations are **presence** (`'Signature' not found` / error-code table `(%d) Sig. not found`) and **length** (`The signature length does not match` / `(%d) Sig. size error`); then the referenced payload is authenticated by the **`---- Security Check ----` step which is the CRC compare** (`CXF_SecurityCheck` → `ERROR**CRC ERROR data[%#x] calc[%#x]`, APL `0x477604/0x4473d8`; recovery adds `VCC CRC16 ERROR` `0x10f948`). No crypto import exists in either build and the W4 IV-constant scan found none — **no cryptographic verification of Signature content anywhere on-device** [analysis + cross-ref [store chain §signature verdict](../store-install-chain.md#signature-verdict-proven-negative-within-dump-reach)].
- **Numbered parser error model** (the `(n)` table, APL `0x478b78–0x478f08`): default / HW not found / BAD Sequence / CRC not found / Memory empty / Sig. size error / Sig. not found / Size not found / SW not found / Multi·Wrong SW ID / Multi·Wrong HW ID / File Read error / Wrong SECTION / Wrong CD-Name / Size error / MENU not found / CONFIG not fount [sic] / Index is over / CD-INFO not found / DISC Read Error.
- **Who ships these files:** `[VEBJOBS]`/`vebjobref` ties the media to **VEBA job references** (Volvo workshop back-office), and the recovery path updates an `ODXStudioHeader` (`CXF_SecurityCheckUpdateODXStudioHeader`, twin `0xff390`) — i.e. the descriptor toolchain is the workshop/ODX side, not anything on the HU. Which exact tool emits `SECURITY.DEF` = **[open, runtime]** (workshop capture). The two raw-eMMC occurrences of the `SECURITY.DEF` literal without any filesystem file (W4 whole-image scan, n=4) fit media-carried descriptors whose directory entries were overwritten.

## Sensor record — answers OQ28

Proven path: UDS **routine `31 01 DC0C`** (start) / `31 02 DC0C` (stop) in APL Diag (`UIDiagService_3101DC0C`, requires **defaultSession**) → `IPI_Navi::StartSensorRecord(buffer)` / `StopSensorRecord()` (imports `0x4a0bdc/0x4a0908`; the buffer carries a **file path** — Navi-side handler `[Navi] OnIPI_NaviStartSensorRecord FilePath:%s`, `Navi_Main.dll` `0x162a7e8`, replying via `IPI_Diag::Reply{Start,Stop}SensorRecordEvent` → `OnIPI_DiagReplyStartSensorRecordEvent` `0x33a310`). Navi writes the file using `NSensorLogFile::WriteInitialSensorData(NGyroData*)` + `NSensorData::GetGyroData(i)` — the **same sensor fabric [NEventWatcher](NEventWatcher.md) publishes** (`NSensor*` family, `LS_SNSR.LOG`/`LS_SNI.DAT` blackbox): NEventWatcher is the producer, the record file is a Navi-side snapshot export, and Diag is the controller. Diag additionally consumes the live feed itself (`NSensorData::GetGyroDataList/GetGPSData`, `OnSensorMultiAxisEvent` callback) and can **inject** data: `UIOtherService_SimulateGyroscopicDataOutput` (`RequestSimulateGyroscopicDataOutputReplay` … `IPI_NAVI::StopSensorRecord() is failed` `0x3fc290`) replays gyro values for bench testing. Record layout: not decodable from strings — needs one captured file [open].

## Service history — answers OQ27

- **Interface:** `UIOtherService_ServiceHistoryReadIHU` / `…WriteIHU` classes (`0x4ba3fc/0x4ba4d8`); on the bus these are `IPI_DiagServiceHistoryRead/WriteIHUEvent` ([catalog](ipi-event-catalog.md#diag)) and FIM's `ServiceHistoryRead/WriteIHUFIM` pair (W5: `w7_install\FIM.exe`).
- **Record fields (proven from log strings):** per-event **odometer** + **service code** octets — `ct1_odometer … ct8_odometer` and `ct1_service_code…` — plus `routing_delay_timer`, exposed as charts `sEngMode__SCallMBContactParamInfo` / `…NumInfo` (`Get/SetServiceCallMBContactParametersInfo` `0x365178/0x365288`, field-name table `0x41d760–0x41d824`, `odometer_recent`/`odometer_org` `0x41afe0/0x41b000`; the odometer pair also prints in the recovery engineering menu `(e) Most Recent Odometer : (d) Original Odometer` twin `0xf5538`). "MB" = the Mercedes-Benz service-contact lineage of this platform.
- **Storage:** no file path anywhere for it → written through the `DataManagerNBackup*` NVM stack (`NBackupData::Write/Flush`, item-name pattern `NBP_*_V100`; siblings proven by name: `NBP_PARTNUM_V100`, `NBP_SWDLKEY_V100`, `VCPUEvLogV100`). Exact item name + record header = **[inferred: NVM backup-area record via `DataManagerNBackupUIDiag`]** [open: parse live NBP table].
- **Consumers:** FIM uploads (`FIMSendChart` per W5), the engineering menu, and the workshop via DID `EE` block.

## Workshop data surface (screenshots, DTCs, logs, audit)

- **Screenshots:** routine `31 01 DC08` writes a screenshot file to mounted media (`UIDiagService_3101DC08::WriteScreenShot … Media Full` `0x388d80`); `RequestScreenShotBySWDL` grabs one as flash evidence; a DIM (cluster) capture runs through the diag-command lane (`[CaptureProc] DIM ScreenShotSize == 0` `0x473720`). The `ScreenShots_log` ring + the **five `Diag_ScreenShotLog_1st…5th` threads** (`0x40ef78–0x40f038`) implement the field-known log+screen export bundle — gates: `NSYS_DIAG_LOG_MODE Log_OnOff`, `IsDebugFunctionEnable`, telop-busy, media present (`ScreenShotLog is processing` busy-guard; SD-insert events watched). Matches the community's harvested bundle (SensusProbe / [community: venraij/aoihu `research-ihu-log-export.md`]).
- **Threads (from the `NSystemInfoLib.dll` thread-info table):** `Diag_EtherTcpThread_Event`, `_HU`, `_Serial`; `Diag_EventLogEntry_Ether`; `Diag_LoggingInfo`; **`Diag_MassExportOfLogFiles`**; `Diag_ScreenShotLog_1st…5th`; `Diag_UsbDeviceMonitor` [analysis: NSystemInfoLib string table, 12 `Diag_*` entries].
- **Ethernet/serial tool lane:** `DataManagerEtherCtrlSendThread` pushes named log streams over sockets — sync objects `DIAG_CLINET_SYNC_OBJECT_{EVENT,HU,SERIAL}_LOG_SND` (`0x474000–0x474098`) — to the workshop-tool IP **`198.18.34.1`** (same tool address as [HFDebugIF](../apl-partition.md)); per-port `InitPort` + retry/`send Error` logs; the binary also `listen`s (`accept` imported). **Port numbers are not in the strings** [open]. Serial side: debug-serial buffer registration (`NLogSystem::SetDbgSerialLogBuff`) + `<<<[SerialLogStart:ts]>>>` marker + `setSerialLogSetting@IPI_FIM` routing.
- **DTCs:** the DTC store here is the **IHU's own** subsystem errors — classes `UIOtherService_DTC_{Camera,Sirius,Lost_USB,USB_OVC,IntDev,LVDS,ODP,BT,Display}`; read/export via `RequestDtcInfo`/`GetDtcInfo(Num)` → charts → FIM upload (W5 `DtcInfo`); clear = local `ClearDtcData … DTC Status InitializeAll` (`0x40afc0`) + `UIEngMode_DtcClear` + FIM variant. **Vehicle-side DTCs are proxied from the VCC**: `UIEngMode_ChartVccDtcInfo` / `ChartVccDtcSnapshotInfo` / `VccDtcInfoUpdated` — VCC status/`GetVccBackupPartnumInfo` data comes through the VFunc/network charts (`sEngMode__VccNetworkStatusInfo` etc.); name resolution = binary-search file **`DTC_list.txt`** under `APL\RES` (`DataManagerDtcName::GetDtcName` `0x4747b8–0x474d30`) — **the file is absent from the full APL volume listing (1,309 files) [open: runtime provisioning]**.
- **Audit & SWDL key:** `AuditLogClient` + `AUL_NVMAccesser::GetValue(AUL_{OTA,CERT,SIGN}_PARAMS)` imports mean Diag *reads back* the OTA/cert/sign audit records the `AuditLogLib` senders wrote to NVM (per [store chain](../store-install-chain.md) those senders are FIM-side; recording only, no verification). `GetSwdlKeyInfo` (`0x34eed0`, `0x40a6a8–0x40a7a0`) loads the `SwdlKeyHeader`/`SwdlKeyData` of backup item **`NBP_SWDLKEY_V100`** (`0x425d98`; key-label pool `SWDL_SEC_KEY` `0x425d88`) and logs `result=%d type=%d key=%s` — i.e. **the workshop log prints the key value in cleartext; the record's existence + names are documented here, values deliberately not touched** [analysis; security doctrine]. Chart surface: `UIOther_ChartSwdlKeyInfo` → `setHURecIndicator/setSwVersion@IPI_FIM` upload.
- **Engineering menu (`UIEngMode_*`, 129 chart classes):** the human-readable inventory of what the HU exposes to a workshop/eng menu — `ChartHwInfo`, `ChartSwInfo`, `ChartPartnumInfo`, `ChartDtcInfo`, `ChartVcc*` (node status, network, snapshots, logs, performance), `ChartSensorInfo`, `ChartGps*`, `ChartMost*` (MOST bus topology/error tables), `ChartProhibitionSettingInfo` (lockouts), `ChartTgwParameterInfo`, `ChartNuanceParameterUpdateInfo`, `ChartFactoryInitializationInfo`, `ChartEmcMeasureModeInfo` … A natural map for homebrew "what can a dealer app see".
- **Part numbers:** `RequestBackupPartnumInfo`/`RequestPartnumInfo` read `DataManagerNBackupPartnum` zones `COM_EPNA_AREA_{1ST,2ND,3RD}` with `DM_NBP_VALID` flags — three product-configuration areas (EPNA = the Euro/Pacific/NAm multi-market scheme, *inferred*).

## NAND/NOR executor cross-ref (link only)

Range checks reference 16 of the [35 hardware-storage regions](../hardware-storage.md#nand-memory-map-diagexe-view) by name (`NAND_MEM_ITEM_{RAMIMAGE,RAMIMAGE2}_{A,B}_{TOP,SIZE}`, `SHCORE/2`, `SNAPSHOT(+2/SWDL/SWDL2)`, `SWDL/2`, `NAVI/2`, `APPIMAGE1/2`), NOR bookkeeping items `NOR_MEM_ITEM_{SHCORE_INFO2,NAVI_INFO2,SWDL_INFO}` with flash-program-info records `SH_Module_Program_Info1/2`, `Navi_App_Program_Info1/2`, `SWDL_Program_Info` guarded by a plain sum (`[NOR]Program Control Info Sum error`), `FlashOpenKey` NOR access, `Decompress_Data()` (Okumura codec per store chain). Resume journaling `[SwdlResume] Progress File`, side-flip via `SwdlResume_SetBootArea()` + `NLOADINGINFO::SetBootArea`. Full executor trace: [store chain §executor](../store-install-chain.md#the-executor-swdl-frame-writer-diagexe-proven-answers-open-question-11) — not re-derived here.

## Recovery-bank twin (`out\SWDL\modules\Diag.exe`, 1.4 MB)

Same lineage, different job — a **programming-mode media flasher**, not a workshop hub [analysis: RTTI + import + string diff]:

| Aspect | APL build | recovery build |
|---|---|---|
| `UIDiagService` classes | 294 (full DID/routine zoo) | **46** — sessions only `1002/1082` (programming), small DID subset (`EE22–39`, `EFBF/C1`, `2EF125`), routines `31010205`/`3101FF00`, **`34`/`36`/`37` download services** |
| SWDL engine | `UISwdl_OTA` + `SwdlResume` (OTA lane, VBF search) | `UI_SwdlControl` + disc charts (`ChartDiscInfo`), `UI_Swdl_AppImageUpdate`, `UI_Swdl_PartitionFormat`, `UI_SwdlDspDownload`, `UI_SwdlMOSTSender`, `SwdlGps`, `Swdl_PartitionProcess` |
| Descriptor parser | menu-file grammar (ASCII table) | same grammar **plus** `menu_fScanner/menu_fParser/CVBFMenu/CMenuFrame`, `MENU.CDI`, `P1 VCC Format VBF File` pipeline |
| Integrity | `Security Check` = CRC | `---- VCC Format Security Check ----`, `comSecSigUpdate/Verify/Fin` (container security fields), P1 CRC16 |
| Compat gate | **no** `InstallDataValidationLib` import | imports `SwCompatibleCheck` ✔ (answers W4's importer table) |
| Workshop hub | eng-mode charts 129 + service-history + sensor-record classes | **all absent** (0 UIEngMode, 0 ServiceHistory, 0 SensorRecord — byte-verified) |
| Kept | EtherCtrl classes, log/screenshot core (U88 ScreenShot strings), `GetSwdlKeyInfo`, `SECURITY.DEF`/grammar, `NBP_SWDLKEY_V100`, K2L response relay |
| `SWDL_SEC_KEY` string | present | absent |

Recovery `Startup.exe` launches `HMIManager + Diag + UGW` ([store chain](../store-install-chain.md)); in that bank the **flash payload itself travels as UDS `0x34/36/37`** from the K2L gateway. Entry procedure beyond the NOR selector remains open ([boot-os](../boot-os.md#boot-chain)).

## Data-flow edges

- **In:** `IPI_DiagUdsEvent` (UGW), `IPI_DiagNotifyInstallEvent` (OTAManager), `ReplyDiagCommandFrom<14 domains>`, `Reply{Start,Stop}SensorRecordEvent` (Navi), telemetry subscriptions (GPS position, ADAS messages, audio volumes, Telematics commands, HMI storage/USB events), FIM requests (service history, serial-log setting), USB/sdcard media events, APS config.
- **Out:** `NotifyResponseUds`, `RequestDiagCommandTo<domain>`, `StartSensorRecord@IPI_Navi`, `NotifyInstallStatusEx@IPI_OTAManager`, `NotifyFileCleaner{Run,Stop}`, `NotifyImportExportStart@IPI_DataServer`, `setSwVersion/setSerialLogSetting/setHURecIndicator@IPI_FIM`, `ReqExDeviceDataResetEvent@IPI_Radio`, `ReplyChangeSide`, TCP streams to the tool IP (`198.18.34.1`), `DSK0:/DSK2:` raw writes + NOR program info (executor), `LS_*/log` files, NVM backup records (`NBP_*`, service history), audit reads.
- **Peers:** `UGW.exe` (K2L), `OTAManager.exe` (arbiter), `FIM.exe` (backend hub), `Navi_Main.dll` (sensor record), `Startup.exe` (launches it in both banks), `NEventWatcher` (sensor/NDiag/NSystem fabric underneath).

## Key strings of interest

(short quotes; APL file offsets unless marked; twin marked `T:`)

| String | Why it matters |
|---|---|
| `>>>SWDL<<<PARSER@ PARSER ERROR=%d:%s` | menu-file parser log tag |
| `Missing section:[DOFLASH]` / `"[AUTOMENU]" expected` / `vebjobref expected` | descriptor grammar |
| `The signature length does not match` | the ONLY signature-content check (length) |
| `---- Security Check ----` + `ERROR**CRC ERROR data[%#x] calc[%#x]` | security step == CRC |
| `OnIPI_DiagUdsEvent` / `unexpected command received. id=0x%02X` | UDS handler + whitelist |
| `Not extendedDiagnosticSession (SessionType=%d)` | session-state gate |
| `+++ K2L Security Unlock` (T: UGW) | unlock exists only in recovery gateway |
| `NotifyResponseUds` / `UGW:ResponseUds` (UGW) | response leg |
| `DIAG_CLINET_SYNC_OBJECT_HU_LOG_SND` | named tool-stream lanes |
| `198.18.34.1` | workshop-tool destination |
| `ScreenShots_log` / `Diag_ScreenShotLog_5th` | field-known log bundle |
| `ct1_odometer … ct8_service_code` | service-history fields |
| `[GetSwdlKeyInfo] result=%d type=%d key=%s` | key value logged by OEM (not quoted here) |
| `DTC_list.txt` + `APL\RES` | DTC name-table path (file absent) |
| `[NOR]Program Control Info Sum error!` | NOR program-info integrity = sum |
| `[Navi] OnIPI_NaviStartSensorRecord FilePath:%s` (Navi_Main.dll) | sensor record = path-driven Navi export |

## Homebrew notes

- `IPI_Diag::RequestUds` + response subscription is a **one-line attack surface** for any linked app (see §UDS lane verdict); treat Diag as open territory with session-state as the only lock.
- Subscribing `IPI_DiagReplyEventReceiver` gives free visibility of every app domain's diag replies (ChangeSide, sensor-record, per-domain diag commands) — passive, zero-risk reconnaissance.
- The `UIEngMode` chart zoo is what a workshop tool sees — replicate request shapes from the catalog + this page before probing.
- Don't: enter programming session (`NBackupSystem::Lock` + telop + session timers), fire `0x31` routines, or touch `2E*` writes on a live unit.

## Open questions

1. EtherCtrl/serial lane **port numbers + frame format** (streams named, ports runtime-assigned) — capture with a listening tool during a workshop session.
2. **Where K2L `Security Unlock` terminates** (edge node/VCM vs `VCPU`/SH-core) — bench: vcm-simulator + K2L capture; seed/key values stay unpublishable [runtime].
3. `AUTOMENU` trigger + `[VEBJOBS]` job semantics; which workshop tool ships `SECURITY.DEF` [runtime/workshop trip].
4. Exact **service-history NVM item** name/record layout (fields known, item name inferred).
5. `DTC_list.txt` provisioning at runtime (not in APL listing) — where does it come from (HDD? update media?).
6. Sensor-record **file format** (one captured `FilePath:%s` artifact settles it).
7. `UIDiagService_1081/1082/1083` variants vs `100x` (supplier-specific twin sessions? only visible via live traffic).

## Evidence log (dated, append-only)

- 2026-12-29 — W7 diag pass. Manual PE import parse (both builds; auto-parser blind to their import dir): 16 DLLs/965 vs 18/749 names. RTTI census 759 vs 284 classes → virtual-ECU service table (294 `UIDiagService*` incl. sessions `1001–1003/1081–1083`, DIDs `22/2E 433D…EFC2`, `2F DB0xx`, routines `01/02/03 × 800B/DC00–DC1C/204A`); twin = 46 (programming-only, `34/36/37`). UTF-16-aware string sweeps (22,547/4,069 lines; first attempt with raw-NUL UTF-16 lines discarded — negative greps re-run). Menu-file grammar region fully extracted (`0x481c78–0x4828b4` + UTF-16 error table `0x478b78–0x478f38`); signature verdict = presence+length only, content check = CRC (no crypto imports in either build, consistent with W4 IV-constant scan). UDS lane: dump-wide symbol scan — request sender = UGW only (`RequestUds`+`SubscribeNotifyResponseUds`), handler = Diag only, download lane recovery-only (`UI_SwdlControl` 0x34/36/37); recovery UGW = K2L gateway w/ Security Unlock/Lock, VCPU/CSD routing, dummy TesterPresent. Responder map for `ReplyDiagCommandFrom*` (17 binaries). Sensor record: routine `DC0C` → `IPI_Navi StartSensorRecord(FilePath)` (Navi-side strings) on the NEventWatcher `NSensor*` fabric. Service history: `ct1–8 odometer/service-code` fields; NVM `DataManagerNBackup*` storage (item name open). Screenshot/log: 5 `Diag_ScreenShotLog_*` threads, routine `DC08`, `198.18.34.1` EtherCtrl push, `Diag_MassExportOfLogFiles`. DTC model: local subsystem classes + VCC proxy + `DTC_list.txt` lookup (file absent from APL listing). Audit: `AUL_NVMAccesser` getters; `NBP_SWDLKEY_V100` read-back (values untouched). No `.i64` created; IDA not needed.
