# APL binary import map

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/apl_imports.py <fatout/apl> --fatout <fatout> --configs <fatout/apl-config>` (`generated 2026-12-29T05:48:04Z`).

Evidence base: IHU 3.2 **APL** partition (FAT32, partition 3 of the eMMC image, base LBA 3145728 = the OEM app partition, runtime `\SD2\APL`). Carves and sha256s live locally under `fatout/apl/` (54 binaries + configs in `fatout/apl-config/`) and `fatout/` (7 earlier carves); none are stored in this repo. Import and export data: `pefile` import directories; role strings: ASCII/UTF-16 string triage of the carves. See [methodology](../methodology.md).

APL holds one flat app directory (LFN dir names decode to garbage — cluster/size fields remain reliable), a `Qt\` plugin/qml tree, and a resource subtree (maps/speech/sms). **All 31 EXEs are native (WinCE/ARMv7, `C:\SPAIHU\M-CPU\…` build lineage)**; the Qt side is one binary (`QtArbiter.exe`) hosting Qt 5.1 tile apps. Import counts omit `COREDLL`/CRT plumbing (except for binaries that import nothing else); `IPI IF` lists the `IPI_<domain>ExtIF` interfaces the binary binds — i.e. which bus domains it owns or consumes.

## Mystery verdicts

| Name | Verdict | Confidence |
|---|---|---|
| `ADB.exe` (2.9 MB) | Address-**Book** **D**atabase service — *not* Android Debug Bridge | high |
| `TOM.exe` | **T**iny **O**utput **M**anager — Resona amp/DSP audio-path control | high |
| `DiPO.exe` + `DiPOAdapter.dll` + `DipoClient.dll` | iPod/iPhone MFi screen-mirroring stack | high |
| `customizedMalloc.dll` | System-wide allocator shim; loaded by `WebKit.dll`, `pthreads.dll`, `icu.dll`, `wceshunt.dll` | high |
| `WatchDog.exe` | Software thread watchdog with detect/fix cycles | high |
| `RSM.exe` | Resource Manager — memory admission control for app starts | high |
| `QtPreloader.exe` | Qt runtime pre-warming helper | high |
| `mdns.exe` | Apple mDNSResponder (Bonjour) daemon | high |
| `FileCleaner.exe` | Asynchronous bulk-delete service | high |

**ADB.exe** — source paths `C:\SPAIHU\M-CPU\ADB\src\DataManager\DBDatabase\…`,
database paths `\HDD5\AddressBook\Phoneme*\ADB_MST_*.DB`, imports
`NVCardParserLib.dll` + `Phonetizer.dll` + BT PBAP callbacks, and
`IPI_TEL::SubscribeADBDownloadStatus` (the phonebook-download progress API)
make this the contacts/address-book backend; the `ADB` IPI domain is its
command surface. The acronym collision with Android Debug Bridge is coincidental.

**TOM.exe** — source path `C:\SPAIHU\M-CPU\TOM\src\TinyOutputManager\AudioPathControl\TinyOutputManager.cpp`
and the log line `[TOM][IF:OUT]RN_TinyOutputInterface_NotifyChangeAudioPath`:
a thin IPI-facing controller (`IPI_TOMExtIF`) that switches output paths on the
Resona audio DSP via `RNCommLib` (Sub-CPU link).

**DiPO stack** — `DipoClient.dll` embeds Apple's AccessorySDK
(`AccessorySDK/Support/*.c`, HTTPServer, Bonjour `_airplay` advertiser,
`Events-*-Encryption-Key` iAP2 session keys) and exports the media plumbing:
`dipo_adapter_send_h264_to_src_filter`, `dipo_command_request_siri`,
`dipo_send_hid_report`. `DiPOAdapter.dll` supplies the wave-in/out + MFi
challenge (`DiPOAtcController::WriteChallengeDataMFi`); `DiPO.exe` is the UI
host (screen mirroring, night mode, touch routing). "DiPO" reads as *Digital
iPod*; it appears in the diagnostic fan-in simply as an IPI client (its own
domain, not the `DIAG` one).

**customizedMalloc.dll** — exports both the WebKit allocator
(`fastMalloc/fastFree/fastMallocStatistics`, WTF `fastMallocMatchFailed`) and
plain `malloc/calloc/realloc/free` overrides plus `setShowOutOfMemoryWebViewCallback`.
The APL byte-search found the import-table string only in: `WebKit.dll`,
`pthreads.dll`, `icu.dll`, `wceshunt.dll` — i.e. the WebKit/Browser family and
the runtime shunts pull the shim; native UICommonLib apps do not.

**WatchDog.exe** — 9 KB, `COREDLL`-only; log vocabulary
`[WDT][CreaateMonThread]` (sic), `Monitor Information [Detect] [Recover] [Fix]`,
per-priority `SW-Cnt/Interval/CheckCnt/FixCnt` — a software watchdog supervising
worker threads and refreshing/restarting them.

**RSM.exe** — PDB `ResourceManager\RSM\RSM.pdb`; owns `IPI_ResourceManagerExtIF`;
reads `\SD2\APL\RES\NATIVE_MANIFEST.ini` and posts
`MM_ChartJudgeAppStartEvent`/`MM_ChartJudgeQtAppStartEvent` — the gate that
decides whether an app fits in memory (see manifest section).

**QtPreloader.exe** — 17 KB; imports Qt5 Quick/Multimedia/Network/Xml plus
`IVIExtension.dll`; embedded QML says *"Qt preLoader app is running.."* — it
warms the Qt runtime/first-launch cost for Qt tile apps.

**mdns.exe** — Apple's mDNSResponder port (`mDNSPlatform*`, `AF_DNSSD`, registry
`SOFTWARE\Apple Inc.\Bonjour\…`). `DipoClient.dll` references
`\SD2\APL\mdns.exe`, so the accessory stack expects it as the shared responder.

**FileCleaner.exe** — owns `IPI_FileCleanerExtIF`; classes
`FileCleaner{HiPriority}FileDeleteThread`, `FileCleanerPartitionInfo` — deferred
mass-deletion (OTA staging, address-book rebuilds) off the app threads.

Honourable mentions: `CommManager.exe` vs `Communication.exe` are *not* the same
layer — the former is the TLS/DNS/firewall *Communicator*, the latter the
iPod/BT accessory hub; `UGW.exe` is a MOST-bus gateway (K2L init, `NMOSTSystem`,
placeholder export `NotifyXXXXUpdated`); `FIM.exe` gates USB mounts into the
map-update backup/activate flow; `HFDebugIF.exe` streams echo-canceller debug
data to a service tool at TCP `198.18.34.1`; `mpp.dll` is Nuance ASR
("Nuance Communications, Inc. ASR Embedded Development System", PCRE) over
`vocon3200_base.dll`; the `Et*` DLLs are the NTG5.0 *error-tolerant* search
family (`EtSqLib` = SQLite, `EtSgstLib` = suggestions) behind ADB's fuzzy search.

## Config and manifest inventory

Carved configs live locally under `fatout/apl-config/` (32 files). Full APL
tree inventory (from the cycle-safe walk): 4 `.ini`, 26 `.xml`, 2 `.conf`,
0 `.json`. There is **no `ManifestFile.ini` anywhere in APL** — the OEM native
apps are described by `NATIVE_MANIFEST.ini`, and `ManifestFile.ini` belongs to
Qt *packages* installed under `\HDD7\Qt\` (see below).

| File | Owner (evidence) | Role |
|---|---|---|
| `RES/NATIVE_MANIFEST.ini` (20.9 KB, Shift-JIS comments) | `RSM.exe` reads `\SD2\APL\RES\NATIVE_MANIFEST.ini` | native app manifest + RSM memory policy |
| `RES/HTTP_CONFIG.ini`, `RES/MSG_CONFIG.ini` | DataServer/DTS paths | HTTP client + messaging config |
| `Telematics/IPCommandBus.ini` | `CommManager.exe`, `Telematics.exe` (`SD2\APL\RES\Telematics\IPCommandBus.ini`) | telematics IP command bus |
| `DlnaConfig.xml` | `DLNA.exe` | DLNA device description |
| `env_*.xml`, `parameter*.xml` | Browser/WebKit | WebKit env/params |
| `*_template.xml` (19, 13–45 B) | Telematics/Messaging | notification payload templates |
| `MimeTypeMemUsage.conf`, `fonts.conf` | WebKit | memory/font config |

### `NATIVE_MANIFEST.ini` (the *native* app manifest)

INI-like, `#` comments in Shift-JIS, two regions delimited by
`START CONFIG … END CONFIG` and `START MANIFEST … END MANIFEST`. The CONFIG
block is the RSM memory policy (values in MB/ticks:
`periodicTimer_Normal`, `periodicTimer_MemoryDepletion`,
`memoryDepletion_Threshold1/2`, `memoryRestoration_Threshold`,
`releaseMemoryResponseTimer`, `restartMemoryTimer`, `memorySpeech_Threshold`).
The MANIFEST block is `*****`-separated records, one row per (app, functionID):

| Field | Meaning (from the file's own comments) |
|---|---|
| `applicationName` | app name (matches IPILib's app registry) |
| `applicationID` | numeric app id |
| `functionID` | function/feature id gated by this record |
| `category` | 1 Navi · 2 Media · 3 Phone · 4 Extra · 5 Tile-only/other |
| `priorityPoint` | arbitration priority |
| `minimumRequiredMemorySize` | MB required to start (RSM admission) |
| `facade` | 1 = blocking entry: refuse *other* apps while this runs |

### `ManifestFile.ini` (Qt tile apps) — OpenIHU docs vs reality

The OpenIHU packaging format **is real and unit-verified**: `QtArbiter.exe`
contains `QtArbiterPackageManagerPhase_ReadManifestFile`, the literal string
`ManifestFile.ini` beside package paths `\HDD7\Qt` / `\HDD7\apl.del`, and
parses the keys `[Common] FormatVersion, PackageID, PartNumber, ApplicationName,
QtVersionRequirement, ApplicationCategory, AudioOutputPriority,
ApplicationVersion, UseApplicationMemory, ViewProcessName, IconPath, IconPathOTA,
IconPathMinimized, AppIcon` and `[TTS*] ApplicationNameTTS`. The doc generator's
`LegacyName, EnableMaximizedTile, [Framework] BuildVersion/IhuGenerations/
AppStatus/EnableAnalytics, ProjectApplicationName` were **not** found as strings
in the unit's parser — extras it ignores. No `ManifestFile.ini` exists in APL:
APL is the OEM partition; tile-app manifests arrive with installed packages.

## Executables

| Binary | sha256-12 | Key imports (dll:count) | IPI IF | Role | Conf. |
|---|---|---|---|---|---|
| `ADB.exe` | `ed29f721acdd` | `IPILib:192` `NStandardLib:134` `UICommonLib:91` `NVCardParserLib:69` `NDeviceLib:47` +9 |  `ADB` | **A**ddress-**B**ook **D**atabase service: contact store on SD/HDD5, BT phonebook download, phoneme generation, vCard import/export | high |
| `AMM.exe` | `921538aba9ba` | `UICommonLib:93` `IPILib:75` `NStandardLib:51` `RNCommLib:30` `NEventBaseLib:18` +3 |  `AMM` | Audio Mode Manager — audio source arbitration and path state machine | high |
| `AndroidAuto.exe` | `da785bdc1b90` | `NDeviceLib:1633` `IPILib:745` `UICommonLib:106` `NStandardLib:65` `RNCommLib:35` +8 |  `AndroidAuto` | Android Auto head-unit application (projected UI) | high |
| `Browser.exe` | `b864c7c103bf` | `IPILib:197` `NStandardLib:167` `UICommonLib:88` `NStorageLib:43` `AppSettingLib:43` +5 |  `Browser` | In-car browser service on the WebKit engine | high |
| `BT.exe` | `f86f561bc6bd` | `IPILib:210` `NStandardLib:120` `UICommonLib:104` `NDeviceLib:87` `APDManagerLib:36` +5 |  `BT` | Bluetooth stack manager: pairing, HFP/PBAP/A2DP orchestration | high |
| `CommManager.exe` | `1dea7928b3b6` | `IPILib:228` `NStandardLib:110` `UICommonLib:98` `NDeviceLib:29` `NStorageLib:19` +10 |  `Communicator` | Connectivity manager ('Communicator' domain): DNS, TLS/cert stores, firewall filters, internet-service requests | high |
| `Communication.exe` | `a44e98e46240` | `NDeviceLib:125` `IPILib:106` `UICommonLib:94` `NStandardLib:47` `NEventBaseLib:17` +2 |  `Communication` | Telephony/eCall HMI layer (`sEmergencyCall__PSAPHMIInfo`/`sBTDevice__SAPDeviceInfo` RTTI; owns `IPI_CommunicationExtIF`) — accessory duties actually sit with DiPO/iAP ([Connectivity](../connectivity.md#bluetooth)); original hub reading: iPod/iAP + BT device event wiring to the HMI | medium |
| `Diag.exe` | `2e5597298c85` | `NDeviceLib:200` `IPILib:172` `AppSettingLib:166` `NStandardLib:110` `UICommonLib:109` +10 |  `Diag` | Diagnostics master — virtual ECU (~290 UDS handlers), flash executor, 14-domain fan-out hub, workshop data terminal ([report](Diag.md)) | high |
| `DIMManager.exe` | `376dad3d25d4` | `GraphicsLib:99` `UICommonLib:96` `NStandardLib:85` `IPILib:75` `EBLib:25` +6 |  `DIM` | Driver Information Manager display service (see [DIMManager dossier](DIMManager.md)) | high |
| `DiPO.exe` | `bb1cbb03fcde` | `NDeviceLib:1734` `IPILib:745` `UICommonLib:106` `NStandardLib:63` `RNCommLib:37` +7 |  `DiPO` | iPod/iPhone screen-mirroring host (MFi): UI/audio/video bridge with device, BT/USB device gating | high |
| `DLNA.exe` | `baa1011d406f` | `NDeviceLib:1635` `IPILib:655` `NStandardLib:105` `UICommonLib:92` `DlnaLib:49` +7 |  `DLNA` | DLNA media server/renderer | high |
| `DTS.exe` | `2594484a7bc3` | `IPILib:193` `NStandardLib:115` `UICommonLib:106` `NStorageLib:57` `NDeviceLib:29` +4 |  `DataServer`,  `FileCleaner`,  `HMI`,  `MapUpdate`, +2 | DataServer: USB data import/export, GPX/VUPX route transfer, SWDL module data | high |
| `DTV.exe` | `bd3916385526` | `NDeviceLib:1615` `IPILib:703` `UICommonLib:117` `NStandardLib:103` `NStorageLib:71` +5 |  `DTV` | Digital TV tuner service | high |
| `FileCleaner.exe` | `e4cac90d4653` | `IPILib:45` `NStandardLib:29` `NDeviceLib:10` `NEventBaseLib:6` `NStorageLib:5` |  `FileCleaner` | Bulk asynchronous file/partition delete service (keeps deletes off app threads) | high |
| `FIM.exe` | `d93e66d53eb3` | `UICommonLib:82` `IPILib:62` `NStandardLib:54` `NDeviceLib:53` `NStorageLib:21` +7 |  `FIM` | Service-backend/telematics hub proxy: `FIM_CmdClient`/`HubClient` TCP, `FIMSendChart` telemetry (`CodeFingerPrint`, `SwdlKeyInfo`), service history, encrypted NVM via UBIQ `SecureFileManagerLib` — **not** an install manager ([correction](../store-install-chain.md#corrections-forced-by-this-pass)) | high |
| `HFDebugIF.exe` | `8f8d37a83700` | `WS2:19` `NDeviceLib:15` `iphlpapi:1` | — | Hands-free audio debug socket server (echo-canceller/mic tuning data to a service tool) | high |
| `MapUpdate.exe` | `3094b1b94888` | `IPILib:147` `NStandardLib:92` `UICommonLib:81` `NStorageLib:49` `NEventBaseLib:19` +4 |  `MapUpdate` | Map update service (SD/OTA map packages) | high |
| `mdns.exe` | `27c13b1b38d0` | `WS2:26` `iphlpapi:8` | — | Apple mDNSResponder daemon (Bonjour; `_airplay` etc.) | high |
| `Messaging.exe` | `6f161f296655` | `IPILib:240` `NStandardLib:109` `UICommonLib:86` `NDeviceLib:27` `AppSettingLib:21` +5 |  `MSG` | SMS/e-mail messaging service | high |
| `OTAManager.exe` | `dd14a83d87ed` | `IPILib:219` `UICommonLib:102` `NStandardLib:96` `NStorageLib:35` `NEventBaseLib:20` +7 |  `OTAManager` | OTA package manager (uses InstallDataValidationLib) | high |
| `Player.exe` | `eac3b477bb4c` | `NDeviceLib:2196` `IPILib:741` `NStandardLib:209` `UICommonLib:167` `NStorageLib:63` +14 |  `AV`,  `Player` | Media player (USB/DVD, Gracenote tagging via gnsdk_*) | high |
| `QtArbiter.exe` | `f86806c0e094` | `NDeviceLib:1627` `IPILib:794` `NStandardLib:120` `UICommonLib:110` `NStorageLib:54` +8 |  `QtArbiter` | Qt app lifecycle + package manager (dossier maintained separately) | high |
| `QtPreloader.exe` | `6054ed49a493` | `Qt5Core:39` `Qt5Xml:24` `Qt5Multimedia:10` `Qt5Network:6` `IVIExtension:5` +4 | — | Qt runtime pre-warm helper: instantiates QML/network/media objects before first app launch | high |
| `Radio.exe` | `1e792d9f02a8` | `NDeviceLib:1661` `IPILib:715` `NStandardLib:133` `UICommonLib:122` `RNCommLib:64` +5 |  `Radio` | AM/FM/DAB radio tuner service | high |
| `RSM.exe` | `074f46bd6126` | `IPILib:101` `UICommonLib:92` `NStandardLib:51` `NEventBaseLib:16` `NStorageLib:5` +3 |  `ResourceManager` | Resource Manager: memory-budgeted app-start admission using `NATIVE_MANIFEST.ini` | high |
| `TEL.exe` | `c1ff38325e4e` | `IPILib:314` `NStandardLib:127` `UICommonLib:103` `NDeviceLib:90` `NStorageLib:22` +5 |  `TEL` | Telephony (HFP) service | high |
| `Telematics.exe` | `ea5520b14916` | `IPILib:198` `NStandardLib:140` `UICommonLib:87` `AppSettingLib:56` `NEventBaseLib:19` +5 |  `Telematics` | Telematics/connected-services app (IP command bus) | high |
| `TOM.exe` | `613dc17a0d22` | `IPILib:81` `NStandardLib:47` `RNCommLib:20` `NDeviceLib:14` `NEventBaseLib:8` +2 |  `TOM` | Tiny Output Manager — audio output-path control on the Resona amp/DSP (Sub-CPU) | high |
| `UGW.exe` | `11e6550c87e3` | `IPILib:92` `NStandardLib:26` `UICommonLib:19` `NDeviceLib:15` `WS2:14` +1 |  `UGW` | Update Gateway — K2L/UDS-over-TCP client relaying workshop UDS into `IPI_Diag` (**this APL build relays `RequestUds`/responses only** — `TransferData`/`SecurityUnlock` are recovery-bank UGW strings, W7 diff; [store chain](../store-install-chain.md), [Diag report §UDS lane](Diag.md#uds-lane-answers-oq26)); also forwards device 'updated' notifications over MOST/K2L | high |
| `WatchDog.exe` | `42b6d9749562` | `COREDLL:20` | — | Software watchdog: monitors worker threads per priority, detects and fixes stalls | high |
| `WLAN.exe` | `805608168bb8` | `IPILib:134` `UICommonLib:108` `NStandardLib:60` `NEventBaseLib:21` `EBLib:20` +3 |  `WLAN` | Wi-Fi façade for the TEM-hosted radio — every AP/STA op round-trips as a Telema command (`Telema->WLAN`); no local 802.11 stack ([Connectivity](../connectivity.md#wlan)) | high |

## OEM and support DLLs

| Binary | sha256-12 | Key imports (dll:count) | IPI IF | Role | Conf. |
|---|---|---|---|---|---|
| `AndroidAutoAdapter.dll` | `e096e44d4b89` | `NStandardLib:42` `LIBEAY32:38` `SSLEAY32:23` `NDeviceLib:8` `WS2:6` | — | Android Auto transport adapter (USB + TLS) | high |
| `APDManagerLib.dll` | `26200d2663fa` | `NStandardLib:62` `NEventBaseLib:13` `NDeviceLib:5` | — | NAPDM accessory-device manager client (device info/diagnosis/remote settings over BT SPP) | medium |
| `bsPatchLib.dll` | `fef172cab704` | `NStandardLib:10` `NStorageLib:8` | — | BSDiff/bzip2 binary patcher for updates | high |
| `customizedMalloc.dll` | `7ee89143e72d` | `COREDLL:19` | — | Allocator shim: WebKit WTF fastMalloc overriding malloc/calloc/realloc/free + OOM callbacks | high |
| `DiPOAdapter.dll` | `c3daf18056b9` | `NStandardLib:38` `DipoClient:9` `NDeviceLib:5` | — | DiPO audio/video adapter: wave-in/out, H264, MFi challenge glue | high |
| `DipoClient.dll` | `248608365294` | `WS2:29` `dnssd:17` `toolhelp:4` `iphlpapi:4` `MMTimer:1` | — | Apple Accessory SDK client: iAP2/Bonjour, H264 video to UI, HID to device, Siri requests | high |
| `dnssd.dll` | `a4351e90cf92` | `WS2:17` | — | Apple Bonjour client library | high |
| `EtFacadeLib.dll` | `5687da97a3cc` | `NStandardLib:119` `NStorageLib:49` `NDeviceLib:18` `NEventBaseLib:6` `AppSettingLib:1` | — | Error-tolerant search facade (NTG5.0 'Et' family) | high |
| `EtlrntLib.dll` | `5195381d9327` | `EtSqLib:17` `EtSgstLib:6` | — | Error-tolerant (fuzzy) search core | high |
| `EtSgstLib.dll` | `836b4aec87cd` | `EtSqLib:2` | — | Suggestion/history search engine (SGST, over EtSqLib) | high |
| `EtSqLib.dll` | `01bfee65f0a6` | `COREDLL:66` | — | SQLite port (`sq*` API) for the Et family | high |
| `InstallDataValidationLib.dll` | `322c8749e922` | `NDeviceLib:6` `NStorageLib:6` `NStandardLib:2` | — | OTA install gate: `StartValidation`/`SwCompatibleCheck{,ForOTA}` — **declared version-compat only, zero crypto strings** (signature check lives elsewhere; W7 hunt) | high |
| `IVIExtension.dll` | `a313a41a2ec8` | `QtVictoriaIF:252` `Qt5Cored:65` | — | Qt IVI plugin for CE — platform services bridge into Qt apps | high |
| `MOST_ML_API.dll` | `afbd8c40161b` | `NStandardLib:66` `NEventBaseLib:12` | — | MOST Media-Library API client | high |
| `mpp.dll` | `182dae0c6946` | `vocon3200_base:14` | — | Nuance ASR embedded speech-engine component (over `vocon3200_base.dll`) | medium |
| `npvolvo.dll` | `0b2602dd374a` | `COREDLL:27` | — | NPAPI plugin bridging WebKit <-> native (day/night, vehicle speed, route, IP radio) | high |
| `NVCardParserLib.dll` | `b1e4e98df23d` | `NStandardLib:24` `NStorageLib:2` | — | vCard parser (used by ADB/Messaging/TEL) | high |
| `qtcontacts_victoria.dll` | `1325920155ea` | `Qt0Contacts:81` `Qt5Core:44` `QtVictoriaIF:9` | — | Qt Mobility contacts backend (Victoria IF) | high |
| `QtGestureLib.dll` | `c984c085b391` | `QtUICommonLib:13` `NDeviceLib:6` | — | Gesture support layer for Qt UIs | high |
| `QtIPCCommLib.dll` | `b22b3a0feb09` | `NStandardLib:77` `NEventBaseLib:13` | — | Qt IPC communication helper | high |
| `qtposition_victoria.dll` | `ea0ff5cc565a` | `Qt5Core:41` `Qt5Location:34` `QtVictoriaIF:5` | — | Qt position backend (Victoria IF) | high |
| `QtRemote.dll` | `ebb41058023f` | `COREDLL:17` | — | Qt Tools remote-debugger module (ships with qt5) | high |
| `qtsensors_victoria.dll` | `b7e316c7ad3c` | `Qt5Sensors:27` `Qt5Core:25` `QtVictoriaIF:5` | — | Qt sensors backend (Victoria IF) | high |
| `QtUICommonLib.dll` | `2bf8b4872a66` | `COREDLL:26` | — | Common Qt UI helpers | high |
| `QtVictoriaIF.dll` | `a352e049bf8b` | `AppSettingLib:221` `NStandardLib:96` `NDeviceLib:64` `QtIPCCommLib:35` `NEventBaseLib:24` +7 | — | Qt <-> Victoria platform integration bridge (see [import graph](import-graph.md)) | high |
| `RemoteAccessLib.dll` | `f815c9cda955` | `WS2:26` `NStandardLib:20` | — | DfT remote-access socket server (`RAL_*` packet receiver/transmitter) | medium |
| `RTPLib.dll` | `9e4a8682ae3e` | `WS2:16` `NStandardLib:5` `MMTimer:1` | — | RTP/UDP streaming client-server library | high |
| `victoriaengine_ng.dll` | `8dc27c9d10fc` | `Qt5Core:100` `Qt5Multimedia:69` `QtVictoriaIF:24` `Qt5Gui:4` | — | Qt Multimedia backend — 'victoriaengine_ng' media engine | high |
| `wceshunt.dll` | `130231227fcd` | `customizedMalloc:4` | — | WinCE compatibility shunt (ANSI/WCE API forwarding, CRT bridges) | high |
| `XMLParser.dll` | `83f92d971ed9` | `NStandardLib:39` `NStorageLib:29` | — | XML parsing utility library | high |

## Third-party runtimes present in APL (catalogued, not carved)

| Set | Role |
|---|---|
| Qt5* (22 DLLs) | Qt 5.1 for WinCE/ARM framework (Core/Gui/Widgets/Qml/Quick/WebKit/…) |
| Qt0{Contacts,Organizer,Versit,VersitOrganizer}.dll | Qt Mobility modules |
| WebKit.dll (18 MB) | WebKit browser engine (paired with npvolvo.dll, flashlite4_arm.dll) |
| flashlite4_arm.dll | Macromedia/Adobe Flash Lite 4 |
| gnsdk_*.dll (6) | Gracenote SDK (music recognition/playlist) |
| icu*.dll / icudt42l.dat | IBM ICU (i18n) |
| libeay32.dll / ssleay32.dll / openssl.cnf | OpenSSL (WinCE build) |
| zlibce.dll / pthreads.dll / msvcr90.dll | WinCE runtime libraries |
| dnssd.dll (carved above) | Apple Bonjour client |

Confidence: **high** = PDB/source path or self-describing strings; **medium** = behaviour inferred from imports/strings; unclassified rows need analysis. Regeneration picks up added carves automatically — classify them here in `ROLES`.
