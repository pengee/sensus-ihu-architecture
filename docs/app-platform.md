# App Platform & HMI

Evidence base: OpenIHU / sensus-sdk / SensusProbe field docs + IDA pass on `QtArbiter.exe` and `HMIManager.exe` string tables (2026-12-29, wave **W4**). This page indexes how software gets onto the unit and runs; it links out instead of duplicating the community SDK docs.

## Two app kinds

| | Qt tile apps | Native WEC7 apps |
|---|---|---|
| Runtime | `QtArbiter.exe` runs packages in `\HDD3\Qt\0x<PkgID>\` | plain EXE (autostart-hook technique) |
| UI | QtQuick 2.0 / Qt 5.1 tiles in the HMI grid | own topmost window (cannot register as HMI screen — FDB client whitelist, see [IPC & Buses](ipc-buses.md#hmi-fdb-lane)) |
| SDK | [OpenIHU SDK](https://github.com/x119/OpenIHU) (`sdk/`; community project orig. x119, actively maintained fork at [pengee/OpenIHU](https://github.com/pengee/OpenIHU)), [sensus-sdk](https://github.com/sls13n/sensus-sdk) recon, Sasdallas CMake SDK (upstream removed from GitHub 2026-12-29; see [sources](sources.md)) | OpenIHU clang/lld toolchain docs |
| Keys | steering-wheel keys via QtArbiter (`NTF_notifyKeyEvent`) | touch only, no wheel keys |

[community: OpenIHU `sdk/docs/qt-apps.md`, `native-apps.md`, `toolchain.md`; system-notes]

## The app host: `QtArbiter.exe`

Deep pass published as [QtArbiter dossier](modules/QtArbiter.md) (W4). The load-bearing facts:

- **Install/update/uninstall are phase state machines** over ZIPs staged in `\HDD7\apl` (`.zip` in, `.del` processed). Checks performed: HDD size, `ManifestFile.ini` presence, declared versions — **nothing cryptographic** [analysis: phase vftables + whole-binary sweep]. Package identity is a DWORD `pkgid` with a per-app `QtXMLConfig` database.
- **`ManifestFile.ini` full key set** (from the arbiter's own string table, superseding the partial community list): `FormatVersion`, `PackageID`, `PartNumber`, `QtVersionRequirement`, `TileTemplate`, `ApplicationCategory`, `ApplicationName` (+ `ApplicationName<LANGUAGE>` ~40 locales + `ApplicationNameTTS`), `ApplicationVersion`, `AudioOutputPriority`, `UseApplicationMemory`, `IconPath`/`IconPathOTA`/`IconPathMinimized`, `ServiceProcessName%d`/`ServicePriorityLevel%d` (indexed background services), `ViewProcessName`, `SnapshotLogLevel`, `InternetNavi`. Format remains **UTF-16LE with BOM** [community: OpenIHU qt-apps].
- **Arbitration is memory pressure**: `MemMonitorTime` + `RequestFree/RequestTerm/ForceTerm` timeouts and percents — the arbiter asks apps to free memory, then requests termination, then kills; well-behaved apps answer the IPI `RequestStopProcessing` handshake. `UseApplicationMemory` sizes your app's budget; `AudioOutputPriority` decides who keeps sound (matters for emulators/players).

## Package format essentials

- Tile package: zip with `ManifestFile.ini` + `app\` payload; PackageID conventions 0x50–0xFF homebrew range / `0x4F49xxxx`-style part numbers [community: OpenIHU qt-apps; sensus-sdk]. Deployed trees at `\HDD3\Qt\0x<PkgID>\app`, icons in `\SD\Qt\APPICON` [community: deploy tooling].
- `SpaApplicationViewer` + `HmiShellBridge` SPA shim behavior: sensus-sdk `Shared_SPA_SDK_Runtime.md` [community].

## Install channels (proven)

1. **USB "Gracenote update" VBF** — one VBF at FAT32 stick root; part-number version letters must increase monotonically; ~4–5 min lock period [field: SensusProbe/SensusDoom practice; community: SensusDoom README]
2. **Homebrew store** (`aaayd/SPAppstore`): repo of `spappstore.json` + packaged VBFs, installed OTA from the unit [community]
3. **DoIP/UDS flasher** — `ecu_address` as UDS CAN ID (e.g. 0x1201), 0x27 unlock; community tooling (OrBit/DSA class) [community: aoihu `updates/vbf-ihu-install.md`]

VBF container: block framing + CRC16-CCITT/CRC-32 [community: OpenIHU `deployment.md`]; 0x10 payload codec solved as **Okumura LZSS EI=10/EJ=4** [community: aoihu `updates/vbf-0x10-codec.md`]. On-unit chain analysis: [Store & install chain](store-install-chain.md) (W4).

## FDB — the whitelist, now verified

HMIManager accepts exactly **25** FDB client names, read verbatim from its string table: `ANDROIDAUTO, RSM, DiPO, Telematics, OTAManager, COMMUNICATION, WLAN, QtArbiter, DIM, MapUpdate, DTV, Messaging, COMMMANAGER, BROWSER, DTS, Navi, TOM, Player, VF, ADB, TEL, Radio, AMM, BT, DIAG` (firmware ships the `COMMMANAGER` typo) [analysis: W4]. Practical consequence unchanged: homebrew UIs are **tiles or own-window**; the FDB lane (and with it, official HMI screen slots) is closed — but note the whitelist gates *registration*, not the underlying shared-memory/NEvent transports ([Security](security.md#process-level-access)).

## Breaking the APL partition open (2026-12-29)

`\SD2\APL` (FAT p3) was never enumerated statically — a cycle-safe FAT walk (2026-12-29) recovered **the entire OEM app suite**: 34 executables + full Qt 5 runtime, 352 MiB, all carvable. Inventory + roles: **[APL App Suite](apl-partition.md)** (+ generated [import profiles](modules/apl-imports.md)); DIM content host analyzed in [DIMManager](modules/DIMManager.md); central platform host in [NEventWatcher](modules/NEventWatcher.md).

## Runtime verification bundle (one car trip)

One test app, three probes, same stick-on-mount pattern as SensusProbe/Moon Probe: (A) APS region snapshots ([procedure](vehicle-data.md#runtime-test-procedure-pending-car-trip)), (B) sub-CPU/NEvent event-ID logger (subscribe at the NEvent bus layer — direct `NSubCpuEventCallback` subclassing is ABI-fragile: the base class registers itself into `NSubCpuEvent::callback` and dispatches through relocated tables), (C) FDB/zone-auth probe: attempt `FunctionDBClient` registration as an unknown name and attempt an IPI DIM notification post — answers OQ32 (does anything authenticate above the ACL-free transport?).

## Open questions

1. **RESOLVED 2026-12-29:** `InstallDataValidationLib` callers = SWDL-side `Diag.exe` (compat gate) + `OTAManager.exe` (trash cleanup); `StartValidation`/`SwCompatibleCheckForOTA` have zero callers ([store chain](store-install-chain.md#the-validation-gate-installdatavalidationlibdll-version-compat-only-proven)).
2. IVIExtension widget-state handshake details beyond qt-apps.md; release build vs SDK `.def` parity (binary now carved).
3. **RESOLVED 2026-12-29:** no store client in ROM — the store arrives as a deploy-VBF through the `OTAManager`→`Diag.exe` machinery ([store chain](store-install-chain.md#store-lane-qt-tiles-proven-inferred)).
4. `\HDD7`/`\HDD3` ↔ partition mapping confirmation via NStorageLib `NDEV` (runtime trivial).
5. DIM zone channel auth — [DIMManager](modules/DIMManager.md), runtime bundle probe C.
6. **RESOLVED 2026-12-29:** `ADB`=Address-Book Database, `TOM`=Tiny Output Manager, `DiPO`=Apple MFi screen mirroring → [APL import map](modules/apl-imports.md).
