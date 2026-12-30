# System exports overview — all ROM modules

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/sdk_sweep.py . ihu-dump-analysis/out/RAMIMAGE/modules --overview docs/reference/system-overview.md --defs-dir sdk/def` (generated 2026-12-30T18:47:41Z).

Machine-truth export surface of every RAMIMAGE module, enumerated from the PE export directory (names only, MSVC-demangled for class counting; **no code**). This is the accuracy ground-truth table for the module reports, and the index of what the `sdk/def/` link kit covers. Columns: **named** = exports with a name; **C++** = MSVC-decorated; **C** = undecorated; **ord** = ordinal-only (unnamed); **cls** = distinct demangled classes; **inv** = the count in `inventory.py` (a ✗ mismatch is a flag, usually a counting difference).

| Module | Bucket | Named | C++ | C | Ord | Cls | Inv | Top classes |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `AAPSourceFilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `ASFAVSplitter` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `AVIAVSplitter` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `AppLanguageLib` | misc | 16 | 0 | 16 | 0 | 0 | 16 | — |
| `AppLoader` | app-shell | 20 | 20 | 0 | 0 | 1 | 20 | `NIPodTList<>` |
| `AppProfileLib` | misc | 7 | 7 | 0 | 0 | 2 | 7 | `AppProfileLib`, `const AppProfileLib` |
| `AppSettingLib` | vehicle | 2511 | 2511 | 0 | 0 | 41 | 2511 | `APS_SharedMemoryLocalConfigGetter`, `APS_UserDataSetting`, `APS_UserDataEditor`, `APS_SharedMemoryUserDataPersonalSettingsGetter` |
| `AuditLogLib` | media | 74 | 74 | 0 | 0 | 18 | 74 | `AuditLogServer`, `AuditLogServerWithThread`, `AuditLogClient`, `AUL_NVMAccesser` |
| `BCO` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `BTCENDIS` | connectivity | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `BTSourceFilter` | connectivity | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `CPManager` | misc | 313 | 313 | 0 | 0 | 45 | 313 | `CPM_EntryAbstract`, `CPM_Interface`, `CPM_ResourceManager`, `CPM_Util` |
| `CRYS` | misc | 84 | 0 | 84 | 0 | 0 | 84 | — |
| `CRYS_SST` | misc | 19 | 0 | 19 | 0 | 0 | 19 | — |
| `CamEvRecv` | graphics | 20 | 20 | 0 | 0 | 1 | 20 | `NIPodTList<>` |
| `CryptoCellDriver` | security | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `DDI_RGX` | graphics | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `DLNASourceFilter` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `DMARDSK` | storage | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `DRF` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `DSFilterGetConst` | media | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `DTD` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `DTDVideoRenderer` | graphics | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DVDWrap` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `DecoderFilterH264` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DecoderFilterMp2v` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DecoderFilterMp4v` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DecoderFilterVc1` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DipoSourceFilter` | builtin-app | 5 | 1 | 4 | 0 | 1 | 5 | `CPushH264Source` |
| `DivXAVSplitter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DivXAVSplitterPULL` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DivXSubtitleDecoder` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `DivXVideoDecoder` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DivXVideoRenderer` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `DllHeapInfoExt` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `DlnaLib` | misc | 679 | 647 | 32 | 0 | 35 | 679 | `Common`, `OS`, `IXML`, `DlnaMrd` |
| `DumCtr` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `EBLib` | app-shell | 2283 | 2283 | 0 | 0 | 199 | 2283 | `EB_UIComponent`, `EB_Sco`, `EB_UISco`, `EBLibThread` |
| `EtherControl` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `FMD` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `FTD` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `FdpmDrv` | misc | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `FdpmIF` | misc | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `FilterCommon` | media | 57 | 57 | 0 | 0 | 12 | 57 | `CCyclicLogger`, `CProcessingTimeLogger`, `CSyncReadWrapper`, `CSyncReadWrapperBase` |
| `FontEngine` | misc | 26 | 18 | 8 | 0 | 4 | 26 | `NScalableFontParam`, `NFontImageInfo`, `NFontGlyphsInfo`, `NFontGetLigatureParam` |
| `FontLib` | misc | 469 | 469 | 0 | 0 | 113 | 469 | `NScalableFontManager`, `NFontManager`, `NScalableFontAccess`, `NFontDataAccess` |
| `GestureLib` | misc | 143 | 143 | 0 | 0 | 12 | 143 | `TGestureLib`, `GestureLib`, `GestureComponentIDTable`, `GestureLogFile` |
| `GraphicsLib` | graphics | 2374 | 2362 | 12 | 0 | 295 | 2374 | `NCanvas`, `NGLESObject`, `NBitmap`, `NGraphicDevice` |
| `GweUser` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `HMIFacadeLib` | misc | 33 | 0 | 33 | 0 | 0 | 33 | — |
| `HMIManager` | app-shell | 23 | 20 | 3 | 0 | 1 | 23 | `NIPodTList<>` |
| `HMI_TTSUtility` | misc | 64 | 64 | 0 | 0 | 8 | 64 | `NIPodTList<>`, `VOM_TTSUtilIpiCompDataInfoObjList`, `VOM_TTSUtility`, `VOM_TTSUtilIpiCompDataInfoObjListIterator` |
| `INIT` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `IPILib` | ipc-bus | 8192 | 8192 | 0 | 1662 | 2053 | 9854 | `IPI_HMIManager`, `IPI_HMIRequestEventReceiver`, `IPI_VoiceMessage`, `IPI_CommunicatorExtIF` |
| `JITDbgrDLL` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `JITDbgrEXE` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `LGD` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `LGDWrap` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `LVS` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `MKVAVSplitter` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `MLB_MEP` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `MON` | graphics | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `MP4AVSplitter` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `MP4Splitter` | media | 6 | 2 | 4 | 0 | 2 | 6 | `CCyclicLogger`, `CProcessingTimeLogger` |
| `MPGAVSplitter` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `MelcoDecoder_ARM` | media | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `MelcoEncoder_ARM` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `MicroDVDParser` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `MmngrDrv` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `MmngrIF` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `NDeviceLib` | platform-lib | 8192 | 8192 | 0 | 1257 | 1808 | 9449 | `NIPodTList<>`, `NDiskPlayer`, `NIPodEventCallback`, `NSiriusRadioSystem` |
| `NEventBaseLib` | ipc-bus | 464 | 464 | 0 | 0 | 83 | 464 | `NHandlerBase`, `NEventHandler`, `NEventTransmitter`, `NProcFuncProxy` |
| `NEventWatcher` | ipc-bus | 30 | 30 | 0 | 0 | 2 | 30 | `NIPodTList<>`, `NIPodTListIterator<>` |
| `NInputMethod` | input | 105 | 105 | 0 | 0 | 13 | 105 | `NInputMethodInternal`, `NimFindResultList`, `NInputMethod`, `NimFindResultListIterator` |
| `NInputStrokesLib` | input | 48 | 48 | 0 | 0 | 4 | 48 | `NStrokes`, `NInputStrokes`, `const NInputStrokes`, `const NStrokes` |
| `NStandardLib` | platform-lib | 1266 | 1266 | 0 | 0 | 182 | 1266 | `NString`, `NTime`, `NThread`, `NLogFile` |
| `NStorageLib` | platform-lib | 968 | 968 | 0 | 0 | 140 | 968 | `NBackupAreaMng`, `NFileManager`, `NBackupSdMng`, `NFile` |
| `NSystemInfoLib` | platform-lib | 124 | 124 | 0 | 0 | 52 | 124 | `NEventTbl`, `NProductInfo`, `NThreadInfoTbl`, `NVersionInfo` |
| `NVS` | platform-lib | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `Navi` | builtin-app | 20 | 20 | 0 | 0 | 1 | 20 | `NIPodTList<>` |
| `Navi_Main` | builtin-app | 23 | 21 | 2 | 0 | 1 | 23 | `NIPodTList<>` |
| `ODPClass` | misc | 18 | 0 | 18 | 0 | 0 | 18 | — |
| `Perf_log` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `Phonetizer` | misc | 305 | 305 | 0 | 0 | 91 | 305 | `VCN_VoconEngine_Base`, `NIPodTList<>`, `PhonetizingRequestBase`, `PHZ_LUT_KeyValuePairObjList` |
| `PhysicalMemory` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `QtXMLConfig` | qt-runtime | 45 | 45 | 0 | 0 | 2 | 45 | `QtXMLConfig`, `const QtXMLConfig` |
| `RNCommLib` | misc | 140 | 86 | 54 | 0 | 13 | 140 | `RNCommMgr`, `NIPodTList<>`, `RNComm_Data`, `ResonaCmdEvent` |
| `RNLogGeneratorLib` | misc | 58 | 58 | 0 | 0 | 8 | 58 | `RNLogGenerator`, `RNLogGeneratorForRN`, `RNLogGeneratorForDL`, `RNLogGeneratorForRC` |
| `RSMLD` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `S3ctlDrv` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `S3ctlIF` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `SEP` | misc | 25 | 0 | 25 | 0 | 0 | 25 | — |
| `SPCacheLib` | misc | 16 | 16 | 0 | 0 | 1 | 16 | `SPCache` |
| `SPCoreLib` | misc | 10 | 10 | 0 | 0 | 1 | 10 | `SPCore` |
| `SRD` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `SSAParser` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `SST6` | misc | 64 | 0 | 64 | 0 | 0 | 64 | — |
| `SUBCPU_SCIF` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `SYS` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `SecureFileManagerLib` | security | 25 | 20 | 5 | 0 | 1 | 25 | `NIPodTList<>` |
| `SharedMem` | storage | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `Startup` | app-shell | 20 | 20 | 0 | 0 | 1 | 20 | `NIPodTList<>` |
| `StartupLib` | app-shell | 10 | 10 | 0 | 0 | 3 | 10 | `StartupObject`, `StartupPlayWaitObject`, `int const StartupObject` |
| `StreamCacheLib` | misc | 8 | 8 | 0 | 0 | 1 | 8 | `StreamCache` |
| `StreamCoreLib` | misc | 23 | 23 | 0 | 0 | 10 | 23 | `StreamCore`, `StreamProtocol`, `StreamProtocolHttpPro`, `StreamProtocolIcy` |
| `StreamProtocolLib` | misc | 59 | 59 | 0 | 0 | 10 | 59 | `StreamProtocol`, `StreamProtocolIcy`, `StreamProtocolHttpPro`, `StreamProtocolRtsp` |
| `StreamingSourceFilter` | media | 31 | 27 | 4 | 0 | 4 | 31 | `CCyclicLogger`, `CProcessingTimeLogger`, `class CCyclicLogger * CCyclicLogger`, `enum CCyclicLogger::FILTER_LOG_LEVEL CCyclicLogger` |
| `SubRipParser` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `SubTitleDecoder` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `SubViewerParser` | media | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `SystemSettingLIB` | misc | 15 | 15 | 0 | 0 | 2 | 15 | `SystemSettingLIB`, `const SystemSettingLIB` |
| `UICommonLib` | app-shell | 1405 | 1405 | 0 | 0 | 207 | 1405 | `UserInterfaceCommon`, `UI_FunctionDBClient`, `UI_CommonDataManager`, `UI_FileUtility` |
| `USBHostFuncSw` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `UsbDummyClient` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `VOS6` | misc | 17 | 0 | 17 | 0 | 0 | 17 | — |
| `VehicleFunction` | vehicle | 20 | 20 | 0 | 0 | 1 | 20 | `NIPodTList<>` |
| `VrFilter` | builtin-app | 35 | 0 | 35 | 0 | 0 | 35 | — |
| `VspmDrv` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `VspmIF` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `WSCF` | misc | 33 | 33 | 0 | 0 | 6 | 33 | `ControlBase`, `Gzip`, `Base64_lib`, `Base64Base` |
| `WindowsCodecs` | media | 115 | 0 | 115 | 0 | 0 | 115 | — |
| `WindowsCodecsExt` | media | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `XBD` | misc | 30 | 0 | 30 | 0 | 0 | 30 | — |
| `aacdecfilter_adif` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `aacdecfilter_adts` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `aacdecfilter_raw` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `aaclcdec` | media | 15 | 0 | 15 | 0 | 0 | 15 | — |
| `aacparser` | media | 7 | 2 | 5 | 0 | 2 | 7 | `CCyclicLogger`, `CProcessingTimeLogger` |
| `ac3decfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `afd` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `alpcd` | misc | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `aoap` | misc | 13 | 0 | 13 | 0 | 0 | 13 | — |
| `aoap_class` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `asyncmac` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `autocomp` | misc | 22 | 0 | 22 | 0 | 0 | 22 | — |
| `autopmapi` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `bfe` | misc | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `binfs` | storage | 29 | 0 | 29 | 0 | 0 | 29 | — |
| `bt_a2dp` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `bt_dun` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `btapi4` | connectivity | 418 | 0 | 418 | 0 | 0 | 418 | — |
| `busenum` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `ccfgsvc` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `cd` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `cdfs` | misc | 31 | 0 | 31 | 0 | 0 | 31 | — |
| `cdrom` | misc | 20 | 0 | 20 | 0 | 0 | 20 | — |
| `ceddk` | misc | 80 | 0 | 80 | 0 | 0 | 80 | — |
| `celan_felic_r8a7790` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `cereg` | misc | 21 | 0 | 21 | 0 | 0 | 21 | — |
| `client_um` | misc | 144 | 0 | 144 | 0 | 0 | 144 | — |
| `com16550` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `coredll` | os-core | 2193 | 45 | 2148 | 23 | 6 | 2216 | `std`, `type_info`, `std::exception`, `const std::exception` |
| `cpucom` | misc | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `credprov` | misc | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `credsvc` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `crypt32` | security | 141 | 0 | 141 | 0 | 0 | 141 | — |
| `cxport` | misc | 56 | 0 | 56 | 0 | 0 | 56 | — |
| `dcl` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `dcomssd` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `ddi_nop` | graphics | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `device` | os-core | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `devmgr` | os-core | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `dhcp` | connectivity | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `dhcpsrv` | connectivity | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `dhcpv6` | connectivity | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `diskcache` | storage | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `dllhost` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `dnsapi` | connectivity | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `downmixer` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `downmixerfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `dps` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `dps_autoapp` | misc | 12 | 0 | 12 | 0 | 0 | 12 | — |
| `drc` | misc | 12 | 0 | 12 | 0 | 0 | 12 | — |
| `eMMCMntErr` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `ehci` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `exfat` | storage | 35 | 0 | 35 | 0 | 0 | 35 | — |
| `fatutil` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `filesys` | os-core | 34 | 0 | 34 | 0 | 0 | 34 | — |
| `flacdec` | media | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `flacdecfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `flacparser` | media | 7 | 2 | 5 | 0 | 2 | 7 | `CCyclicLogger`, `CProcessingTimeLogger` |
| `flexconnect` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `fpcrt` | misc | 0 | 0 | 0 | 95 | 0 | 95 | — |
| `fsdmgr` | storage | 81 | 0 | 81 | 0 | 0 | 81 | — |
| `fwpkclnt` | misc | 113 | 0 | 113 | 0 | 0 | 113 | — |
| `fwpuclnt` | misc | 79 | 0 | 79 | 0 | 0 | 79 | — |
| `gb18030` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `genericdca` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `glslcompiler` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `gwes` | misc | 25 | 0 | 25 | 0 | 0 | 25 | — |
| `hd` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `heaacv2dec` | media | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `hsehet` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `httpd` | misc | 15 | 0 | 15 | 0 | 0 | 15 | — |
| `iPodAtc` | builtin-app | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `iPodAtcWrapper` | builtin-app | 13 | 0 | 13 | 0 | 0 | 13 | — |
| `iccom_if` | ipc-bus | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `icmpcallout` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `ikeext` | misc | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `ipc` | ipc-bus | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `ipconfig` | ipc-bus | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `ipconfig6` | ipc-bus | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `iphlpapi` | misc | 164 | 0 | 164 | 0 | 0 | 164 | — |
| `ipnat` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `ipv6` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `k.MmngrIF` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `k.VspmIF` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `k.ata_hdd` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `k.autocomp` | misc | 22 | 0 | 22 | 0 | 0 | 22 | — |
| `k.ceddk` | misc | 80 | 0 | 80 | 0 | 0 | 80 | — |
| `k.cereg` | misc | 21 | 0 | 21 | 0 | 0 | 21 | — |
| `k.coredll` | os-core | 2190 | 45 | 2145 | 24 | 6 | 2214 | `std`, `type_info`, `std::exception`, `const std::exception` |
| `k.crypt32` | security | 141 | 0 | 141 | 0 | 0 | 141 | — |
| `k.cxport` | misc | 56 | 0 | 56 | 0 | 0 | 56 | — |
| `k.dhcpsrv` | connectivity | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `k.dnsapi` | connectivity | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `k.dps` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `k.dps_autoapp` | misc | 12 | 0 | 12 | 0 | 0 | 12 | — |
| `k.fatutil` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `k.fpcrt` | misc | 0 | 0 | 0 | 95 | 0 | 95 | — |
| `k.iphlpapi` | misc | 164 | 0 | 164 | 0 | 0 | 164 | — |
| `k.locale` | misc | 28 | 0 | 28 | 0 | 0 | 28 | — |
| `k.logdef` | misc | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `k.mmtimer` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `k.msasn1` | misc | 139 | 0 | 139 | 0 | 0 | 139 | — |
| `k.ncrypt` | security | 54 | 0 | 54 | 0 | 0 | 54 | — |
| `k.normalize` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `k.nspm` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `k.otls` | security | 26 | 0 | 26 | 0 | 0 | 26 | — |
| `k.rpcrt4` | misc | 108 | 0 | 108 | 0 | 0 | 108 | — |
| `k.schannel` | security | 33 | 0 | 33 | 0 | 0 | 33 | — |
| `k.secur32` | security | 25 | 0 | 25 | 0 | 0 | 25 | — |
| `k.shaping` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `k.sorting` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `k.spnego` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `k.ssllsp` | security | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `k.toolhelp` | misc | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `k.uspce` | misc | 52 | 0 | 52 | 0 | 0 | 52 | — |
| `k.waveapic` | media | 0 | 0 | 0 | 82 | 0 | 82 | — |
| `k.winsock` | connectivity | 33 | 0 | 33 | 0 | 0 | 33 | — |
| `k.ws2` | connectivity | 85 | 0 | 85 | 0 | 0 | 85 | — |
| `k.wspm` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `kbdNop` | input | 13 | 0 | 13 | 0 | 0 | 13 | — |
| `kbdus` | input | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `kernel` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `keyiso` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `kitl` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `l2tp` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `libGLESv2` | graphics | 284 | 0 | 284 | 0 | 0 | 284 | — |
| `libegl` | graphics | 34 | 0 | 34 | 0 | 0 | 34 | — |
| `libimgegl` | graphics | 52 | 0 | 52 | 0 | 0 | 52 | — |
| `libomxr_cnvosdep` | misc | 22 | 0 | 22 | 0 | 0 | 22 | — |
| `libomxr_cnvpfdp` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `libomxr_utility` | misc | 58 | 0 | 58 | 0 | 0 | 58 | — |
| `libomxr_uvcs_udf` | misc | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `libomxr_videoconverter` | graphics | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `locale` | misc | 28 | 0 | 28 | 0 | 0 | 28 | — |
| `logdef` | misc | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `lpcd` | misc | 8 | 0 | 8 | 0 | 0 | 8 | — |
| `lpcrt` | misc | 17 | 0 | 17 | 0 | 0 | 17 | — |
| `mbridge` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `mgtt_o` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `mlang` | misc | 16 | 0 | 16 | 0 | 0 | 16 | — |
| `mlb` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `mmc` | misc | 12 | 0 | 12 | 0 | 0 | 12 | — |
| `mmcbus` | misc | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `mmtimer` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `mp3dec` | media | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `mp3decfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `mp3parser` | media | 7 | 2 | 5 | 0 | 2 | 7 | `CCyclicLogger`, `CProcessingTimeLogger` |
| `msasn1` | misc | 139 | 0 | 139 | 0 | 0 | 139 | — |
| `msdmo` | storage | 19 | 0 | 19 | 0 | 0 | 19 | — |
| `mspart` | misc | 18 | 0 | 18 | 0 | 0 | 18 | — |
| `msvcr90` | misc | 36 | 2 | 34 | 0 | 0 | 36 | — |
| `msxml3` | os-core | 3 | 0 | 3 | 7 | 0 | 10 | — |
| `ncrypt` | security | 54 | 0 | 54 | 0 | 0 | 54 | — |
| `ndis` | platform-lib | 392 | 0 | 392 | 0 | 0 | 392 | — |
| `ndisconfig` | platform-lib | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `ndisuio` | platform-lib | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `netbios` | platform-lib | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `netio` | platform-lib | 308 | 0 | 308 | 0 | 0 | 308 | — |
| `netlog` | platform-lib | 24 | 0 | 24 | 0 | 0 | 24 | — |
| `netstat` | platform-lib | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `nk` | platform-lib | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `normalize` | platform-lib | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `notify` | platform-lib | 8 | 0 | 8 | 5 | 0 | 13 | — |
| `nsi` | platform-lib | 26 | 0 | 26 | 0 | 0 | 26 | — |
| `nsiproxy` | platform-lib | 8 | 0 | 8 | 0 | 0 | 8 | — |
| `nsisvc` | platform-lib | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `nspm` | platform-lib | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `oalioctl` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `ohci2` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `ole32` | os-core | 125 | 0 | 125 | 0 | 0 | 125 | — |
| `oleaut32` | os-core | 246 | 0 | 246 | 0 | 0 | 246 | — |
| `osaxst0` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `osaxstd` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `otls` | security | 26 | 0 | 26 | 0 | 0 | 26 | — |
| `ping` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `pm` | os-core | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `ppp` | misc | 18 | 0 | 18 | 0 | 0 | 18 | — |
| `quartz` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `redir` | misc | 35 | 0 | 35 | 0 | 0 | 35 | — |
| `regenum` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `relfsd` | misc | 41 | 0 | 41 | 0 | 0 | 41 | — |
| `relfsdext` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `romfsd` | misc | 26 | 0 | 26 | 0 | 0 | 26 | — |
| `route` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `rpcrt4` | misc | 108 | 0 | 108 | 0 | 0 | 108 | — |
| `rpcrt4legacy` | misc | 391 | 0 | 391 | 0 | 0 | 391 | — |
| `sbcdec` | media | 8 | 0 | 8 | 0 | 0 | 8 | — |
| `sbcdecfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `schannel` | security | 33 | 0 | 33 | 0 | 0 | 33 | — |
| `secur32` | security | 25 | 0 | 25 | 0 | 0 | 25 | — |
| `services` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `servicesEnum` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `servicesFilter` | media | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `servicesStart` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `servicesd` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `shaping` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `shell` | os-core | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `shellcelog` | os-core | 13 | 0 | 13 | 0 | 0 | 13 | — |
| `shlwapi` | misc | 302 | 0 | 302 | 0 | 0 | 302 | — |
| `shm` | ipc-bus | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `smbconfig` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `smbserver` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `sorting` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `spms` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `spnego` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `sqapi` | misc | 29 | 0 | 29 | 0 | 0 | 29 | — |
| `src` | misc | 8 | 0 | 8 | 0 | 0 | 8 | — |
| `srcfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `ssbmode` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `ssllsp` | security | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `t9write-cjk` | misc | 35 | 0 | 35 | 0 | 0 | 35 | — |
| `t9write-ucr` | misc | 35 | 0 | 35 | 0 | 0 | 35 | — |
| `t9write` | misc | 39 | 0 | 39 | 0 | 0 | 39 | — |
| `tapi` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `tcpip` | connectivity | 12 | 0 | 12 | 0 | 0 | 12 | — |
| `tcpipreg` | connectivity | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `tfw` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `timezones` | misc | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `toolhelp` | misc | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `tracert` | security | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `tuxera_ntfs` | misc | 33 | 0 | 33 | 0 | 0 | 33 | — |
| `twcache` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `twcfsflt` | misc | 35 | 0 | 35 | 0 | 0 | 35 | — |
| `udevice` | os-core | 0 | 0 | 0 | 0 | 0 | 0 | — |
| `udfs` | misc | 32 | 0 | 32 | 0 | 0 | 32 | — |
| `udfs_melco` | misc | 31 | 0 | 31 | 0 | 0 | 31 | — |
| `ufnDmacLib` | storage | 14 | 0 | 14 | 0 | 0 | 14 | — |
| `ufncdcncm` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `ufnex` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `ufnipod` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `uiproxy` | misc | 8 | 0 | 8 | 0 | 0 | 8 | — |
| `unimodem` | misc | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `upnpcapi` | misc | 25 | 0 | 25 | 0 | 0 | 25 | — |
| `upnpctrl` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `upnphost` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `upnploader` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `upnpsvc` | misc | 12 | 0 | 12 | 0 | 0 | 12 | — |
| `urlmon` | misc | 99 | 0 | 99 | 12 | 0 | 111 | — |
| `usbacm_rndis` | misc | 4 | 0 | 4 | 0 | 0 | 4 | — |
| `usbd` | misc | 18 | 0 | 18 | 0 | 0 | 18 | — |
| `usbdisk6` | storage | 8 | 0 | 8 | 0 | 0 | 8 | — |
| `usbecm` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `usbehid` | input | 13 | 0 | 13 | 0 | 0 | 13 | — |
| `usbhub` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `usbmsc` | storage | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `usbncm` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `usc` | misc | 18 | 0 | 18 | 0 | 0 | 18 | — |
| `uspce` | misc | 52 | 0 | 52 | 0 | 0 | 52 | — |
| `uvcs_cmn` | misc | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `vautov5` | misc | 23 | 0 | 23 | 0 | 0 | 23 | — |
| `ve` | misc | 26 | 0 | 26 | 0 | 0 | 26 | — |
| `veim` | misc | 22 | 0 | 22 | 0 | 0 | 22 | — |
| `vocon3200_asr` | misc | 466 | 0 | 466 | 0 | 0 | 466 | — |
| `vocon3200_base` | misc | 766 | 0 | 766 | 0 | 0 | 766 | — |
| `vocon3200_platform` | misc | 80 | 0 | 80 | 0 | 0 | 80 | — |
| `vocon3200_pron` | misc | 107 | 0 | 107 | 0 | 0 | 107 | — |
| `vocon_ext_heap` | misc | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `vocon_ext_stream` | misc | 11 | 0 | 11 | 0 | 0 | 11 | — |
| `waveapi` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `waveapic` | media | 0 | 0 | 0 | 82 | 0 | 82 | — |
| `wavedevCA1` | media | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `wavedevHF` | media | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `wavedevRG1` | media | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `wavedevRG2` | media | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `wavedev_ho` | media | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `wavedev_usbaudio` | media | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `waveparser` | media | 7 | 2 | 5 | 0 | 2 | 7 | `CCyclicLogger`, `CProcessingTimeLogger` |
| `wininet` | misc | 174 | 0 | 174 | 7 | 0 | 181 | — |
| `wininetui` | misc | 2 | 0 | 2 | 0 | 0 | 2 | — |
| `winnsi` | misc | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `winsock` | connectivity | 33 | 0 | 33 | 0 | 0 | 33 | — |
| `wma9declib` | media | 6 | 0 | 6 | 0 | 0 | 6 | — |
| `wmaProdeclib` | media | 7 | 0 | 7 | 0 | 0 | 7 | — |
| `wmadecfilter` | media | 5 | 0 | 5 | 0 | 0 | 5 | — |
| `wmaparser` | media | 7 | 2 | 5 | 0 | 2 | 7 | `CCyclicLogger`, `CProcessingTimeLogger` |
| `ws2` | connectivity | 85 | 0 | 85 | 0 | 0 | 85 | — |
| `ws2instl` | connectivity | 3 | 0 | 3 | 0 | 0 | 3 | — |
| `ws2k` | connectivity | 67 | 0 | 67 | 0 | 0 | 67 | — |
| `ws2serv` | connectivity | 9 | 0 | 9 | 0 | 0 | 9 | — |
| `wsegl` | graphics | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `wsegl_usermem` | graphics | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `wspm` | misc | 1 | 0 | 1 | 0 | 0 | 1 | — |
| `xBtProt` | misc | 10 | 0 | 10 | 0 | 0 | 10 | — |
| `zlib` | misc | 18 | 0 | 18 | 0 | 0 | 18 | — |
