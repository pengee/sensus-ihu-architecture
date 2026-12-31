# Module report: `NEventWatcher.exe` (central platform host)

**Status:** analyzed (surface + component map; IDA deep pass deferred, not needed for this scope)
**Buckets:** ipc-bus (per inventory) — in reality the **device-server / platform-host monolith** — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · 7,156 KiB · sha256 prefix `a948c274d567` (full in local inventory) · PE link time 2019-02-07 · import/export census + ASCII/UTF-16LE string sweep of the memory-mapped image 2026-12-28; cross-module importer sweep over the 407-module RAMIMAGE bank. In-image source banner: `C:\SPAIHU\M-CPU\NEventWatcher\src\…`.

## Role

The name is inherited from the [NEventBaseLib](NEventBaseLib.md) subscriber class (`NEventWatcher` = the bus watcher that dispatches queued events to `NEventHandler`s), but the process is **not a passive watcher**: it is the M-CPU **device-handler host** — the one process that opens the hardware stream devices of (nearly) every subsystem and republishes all of it as `NDeviceLib` events onto the NEvent bus. Verified in-image: handler classes (`NSystemHandler`, `NBTManagerHandler`, `NTelephoneHfpDevice`, `NDiskHandler`, `NFileHandler`, `NAppleDeviceHandler`, `NAudioPlayerDeviceDShow`, `NDiagHandler`, `NSubCpuHandlerSPA`, `NMostHandler`…) plus `CreateFile`/`IOControl` targets for ~25 device namespaces (table below). It is the **only** importer of `BTAPI4` (the whole Bluetooth stack), the **only** importer of the Melco codecs and `FATUTIL` (client-side), and by far the largest `NDeviceLib` consumer (2,274 imports vs 300 for HMIManager). Candidate role from W3 resolved: **the platform service host the task hypothesized — sub-CPU lane, storage/device notifications, Bluetooth/telephony, media engine, connectivity, and the diag control surface all terminate here** [analysis: imports + class-name string histogram + device-open strings].

The vocabulary is Japanese-market (Melco/Mitsubishi lineage, codename **VICTORIA4**): DSRC/"Lampa", ETC, UTMS infrared beacons, RACS, FM-multiplex VICS, i-mode push, SiriusXM — present in the Volvo SPA build next to the European TMC/MOST paths. On this **EU/Swedish unit** they are string-present but dormant (no VICS service, handlers resident without a device); on **Japanese-market cars they are live** — VICS "simple graphics" pop up in the HMI while driving [analysis: strings; field: daifuku-labs, JP V90 owner].

## Interface (as exported)

| Export group | Purpose | Notes |
|---|---|---|
| 30 exports, all `NIPodTList`/`NIPodTListIterator` template helpers (`?Add@?$NIPodTList@…`) | linked-in template instantiations of the iPod object lists | nobody imports the exe (import graph: 0 consumers) — linker artifact of the static template export spec [open] |

Imports that matter (who it calls), 3,592 imports across 20 DLLs [analysis: import table]:

| DLL | N | Reading |
|---|---:|---|
| `NDeviceLib.dll` | 2,274 | the full device-event vocabulary (family table below) |
| `NStorageLib.dll` | 361 | `NBackupAreaMng*`/`NBackupFlashMng*`/`NBackupSdMng*` (backup-area engine), `NFile`/`NFileManager`, `NFileMediaStatusEvent`/`NFilePartitionInfoEvent`/`NFileSysStatusEvent` |
| `NStandardLib.dll` | 291 | threads, `NFixedCyclicLogFile`/`NCyclicLogFile` (the `LS_*.LOG` fabric), `NProcSharedMemory`, serialize |
| `COREDLL.dll` | 289 | Win32 (mostly ordinals) |
| `BTAPI4.dll` | 199 | **sole consumer** — BT profiles: HFP (codec neg., audio/service links), AVRCP incl. Browse, PBAP (vCard/phonebook pull), MAP (messages/MNS/inbox), DID, OPP server (`XCBOP_StartServer`, `XCBOP_SetBTInboxPath`), SPP/DUN, `MELCO_XCBM_*` link policy/QoS/AFH, `MELCO_BTRF_*` RFCOMM |
| `NEventBaseLib.dll` | 66 | bus TX/RX core: `NEventTransmitter`, `PostEventByProcBit`, `NProcSanitySystem` (watchdog sanity), per-handler `DiagControl` virtual |
| `GraphicsLib.dll` + `FontLib.dll` | 37+8 | text measurement/draw incl. Arabic shaping (`DrawTextArabic`, `NFontDraw`) — no in-image caller log; candidate: phonebook/media text rendering for other surfaces [open] |
| `fwpuclnt.dll` | 16 | **Windows Filtering Platform policy client**: `FwpmFilterAdd0/DeleteById0/Enum0`, `FwpmProviderContext*` — this process owns firewall filter management |
| `NSystemInfoLib.dll` | 14 | `info_table@NHandlerInfo` (device names are table-supplied, see `DIAG_DEVICE_NAME`/`TMC_DEVICE_NAME` strings), `NThreadInfoTbl` |
| `StreamCacheLib.dll` / `SPCacheLib.dll` | 6/1 | `StcInit`/`StcCacheRead`/`StcSetCallbackMetaData`, `SpcInit` — streamed-audio prefetch cache (peers: `DLNASourceFilter.dll`, `StreamingSourceFilter.dll`) |
| `MelcoEncoder_ARM.dll` / `MelcoDecoder_ARM.dll` | 4/2 | **sole consumer** — Melco proprietary codec `MelDcwpEnc{Open,Init,Main,Close}` / `MelDcwpDecoder`; wired to `NSoundEncodeThread` (`NSOUND_ENC_EV_ID_ENCODE`) — speech-payload codec path [exact use open] |
| `FATUTIL.dll` | 3 | `ScanVolumeEx`/`FormatVolumeEx`/`DefragVolumeEx` — in-process volume maintenance |
| `WS2.dll`/`iphlpapi.dll` | 5/5 | sockets + `GetAdaptersAddresses`, `NotifyUnicastIpAddressChange` (adapter monitor `NInternetNetworkAdapterThread`, opens NDIS uio `UIO1:`, sees adapter `BTCENDIS1`) |
| `ole32`/`OLEAUT32` | 8/2 | COM: `CoCreateInstance` of DShow filters, structured-storage helpers |

### The 2,274 `NDeviceLib` imports, by subsystem family

Counts are import-name buckets (some rounding where classes share prefixes) [analysis: demangled-name prefix census]:

| Family (class prefix) | ~N | Subsystem | Notable members |
|---|---:|---|---|
| `NIPod*` | 772 | Apple iAP integration (transport, DB, artwork, tagging, playback) | `NIPodInitializeADCLMessage`, `NIPodPlayStatusInfo`, `NIPodArtworkImageDataMessage`, `NIPodVehicleStatusUpdateParam`, `NIPodBluetoothStatusMessage`, `NIPodRoleSwitchMessage` |
| `NSiriusRadio*` | 267 | SiriusXM notify-event zoo (US-market) | `…NotifyEpgListEvent`, `…NotifySubscriptionDateEvent`, `…NotifySafetyCameraListEvent`, `…NotifyDiagParameterEvent` |
| `NDsrc*` | 134 | **DSRC "Lampa" data-communication unit** (online channel + ETC backend) | `NDsrcLpcpConnectEvent` (LPC link — cf. [NDeviceLib](NDeviceLib.md) transport lane), `NDsrcSpfCertificateEvent`, `NDsrcGetUnitRegistrationInfoEvent`, `NDsrcPush{Init,SendResult,Rerun,Abort}Event`, `NDsrcMemMibEvent`, `NDsrcMemAlloc/WriteEvent` |
| `NTelephone*` | 87 | BT telephony: HFP state, PBAP/MAP devices, AT command layer | `NTelephoneAtSendSmsReq`, `NTelephoneAtReadPhoneBookReq`, `NTelephoneCallStatusEvent`, `NTelephoneVrStatusEvent`, `NTelPushMessageData` |
| `NSound*` | 60 | audio control: volume/attenuation/mic/interrupt/encode | `NSoundEncodeEvent`, `NSoundMicStatusEvent`, `NSoundVolumeStatusEvent`, `NSoundCtrlEvent` |
| `NDisk*` | 59 | CD/DVD mech + disk state | `NDiskStatusEvent`, `NDiskFileEvent`, `NDiskUpdateEvent`, `NDiskErrorEvent` |
| `NSensor*` (+`NGyro`) | 57 | accelerometer/gyro + sensor blackbox | `NSensorEvent`, `NSensorData100ms`, `NSensorLogFile`, `NSensorDataAccess` |
| `NBTManager*` / `NBt*` | 102 | BT manager (inquiry/auth/device state) + media/data (A2DP/SBC, SPP, OPP, audio stream stats) | `NBTManagerAuthenticationEvent`, `NBtAudioStreamStatEvent`, `NBtSppDataEvent`, `NBtObjOppDataEvent` |
| `NFMM*`/`NTMC*`/`NRACS*`/`NUTMS*`/`NBeacon*` | 177 | traffic-data receivers: FM-multiplex (VICS), RDS-TMC, RACS, UTMS beacon | `NFMMReceivableChEvent`, `NTMCPacketEvent`, `NUTMSDataEvent` (`UTMS_ZUKEI_*` = VICS graphics), `NBeaconStatusEvent` |
| `NAud*`/`NVid*`/`NMultimedia*`/`NMedia*` | ~80 | playback event plane (this process **is** the player engine — see below) | `NAudPlayFileInfoEvent`, `NVidPlayDLNASrcCacheStateEvent`, `NMultimediaStatusEvent`, `NMultimediaFolderItemInfoEvent` |
| `NInternet*`/`NIPNetwork*` | 72 | connectivity: RAS dial variants, PDP, i-mode push, signal level | `NInternetConnectPdpEvent`, `NInternetConnectImodePushEvent`, `NIPNetworkCdcMngElementEvent` |
| `NUsb*`/`NHDD*` | 53 | USB storage/hub/overcurrent, HDD state | `NUsbStorageDeviceEvent`, `NUsbOverCurrentEvent`, `NHDDStatEvent` |
| `NETC*` | 41 | ETC tolling | `NETCTollInfoEvent`, `NETCBuzzerInfoEvent`, `NETCHistoryInfoEvent` |
| `NMonitor*` | 35 | external video input: auto-detect, HDCP, camera-MUE, distortion | `NMonitorHdcpAuthStateEvent`, `NMonitorCammueStatusEvent`, `NMonitorDistortionParamEvent` |
| `NSystem*`/`NPower*`/`NMemory*` | 45 | power, shutdown result, time set, system error, watchdog sanity | `NSystemShutdownResultEvent`, `NSystemErrorEvent`, `NPowerEvent` |
| `NMOST*` | 22 | MOST bus rx/tx + connection state | `NMOSTRxConStatEvent`, `NMOSTSendResultEvent`, `NMOSTBinaryQueue` |
| `NGPS*`/`NGps*`/`NLocator*` | 39 | GPS feed incl. **raw nav data**: ephemeris, ionosphere, fw update, antenna | `NGpsEphemerisDataEvent`, `NGpsUtcIonDataEvent`, `NGPSFwUpdateStatusEvent` |
| `NTouchPanel*`/`NRmtCtl*`/`NRotaryCtl*`/`NKey*` | 41 | user input devices (panel via shared memory, remote, rotary) | `NTouchPanelEvent`, `NRmtCtlEvent`, `NRmtCtlLogStatusEvent` |
| `NSubCpu*` | 10 | SH/sub-CPU lane: `NSubCpuSystem::SendCmd`, `NSubCpuCmdEvent` (cf. [NDeviceLib](NDeviceLib.md)) | |
| `NDiag*` | 6 | diag control event | `NDiagControlEvent` |
| `NCarSig*` | 12 | car signal glue | `NCarSigInfoEvent` |

## The `SYS1:` surface — power, watchdog, SRAM, APIX2

`NSystemHandler` (159 in-image strings, the largest single class) opens the OAL device **`SYS1:`** (`NSystemHandler Can not Open Device(SYS1:)`). The `SYS_*` ioctl namespace found in-image (all strings, ASCII): `SYS_INFO`, `SYS_GET_HW_STAT`, `SYS_SRAM_READ` / `SYS_SRAM_WRITE` / `SYS_SRAM_FLUSH`, `SYS_EEPROM_READ`, `SYS_SET_WDT`, `SYS_CLEAR_WDT`, `SYS_WARM_RESTART`, `SYS_HOT_RESTART`, `SYS_POWER_OFF`, `SYS_SET_AUTO_POWEROFF`, `SYS_IO_GET_ANTENNA_STATUS`, `SYS_GET_FILE_ADDRESS`, **`SYS_GET_INAP375T_STAT`** — 15 total.

Confirmed bindings (log strings name the call sites): `SetSystemInfo(){IOControl(SYS_SRAM_WRITE)}` / `GetSystemInfo(){IOControl(SYS_SRAM_READ)}` (a checksummed system-info block living in SRAM), `GetMapProtectKey(){IOControl(SYS_EEPROM_READ)}`, `SetFANStatus(){DeviceIoControl()}`, `IoControl(NSYSTEM_FUNC_WARMRESTART)`, and the cluster-link status:

> `NSystemHandler::DiagCtrlGetAPIX2Status(){IOControl(SYS_GET_INAP375T_STAT)}`

**APIX2 status model:** `DiagControl` is a virtual on `NHandlerBase` (imported from NEventBaseLib) — every handler here implements `DiagControlSetDebugMode`/`…Param` etc.; apps reach it via `NDiagSystem::DiagControlSync` — the exact path [DIMManager](DIMManager.md#internals-analysis-imports-strings) uses. So the INAP375T serializer (see [media-graphics](../media-graphics.md#cluster-display-link-apix2-added-2026-12-29)) has **no app-side driver in this process**: NEventWatcher only brokers its kernel status; the serializer itself stays OAL/early-boot territory. Dedicated diag handler: `NDiagHandler` + `NDiagReqOperator` on device **`DIG1:`**, with `NDiagDeviceSubCpu`/`NDiagSubCpuCallback` forwarding diag traffic over the sub-CPU lane. In-image `NWatchDogVolvoSPA` + `NProcSanityCheck` wiring: this process is also a watchdog participant (`SYS_SET_WDT`/`SYS_CLEAR_WDT`, `LS_SYS.LOG`).

## Device-handle map (stream devices this process opens)

Confirmed by owner-class strings adjacent to the device token [analysis: string neighborhoods]. Tokens seen in the UTF-16 sweep without owner context are marked (*).

| Device | Owner (in-image class) | What it is |
|---|---|---|
| `SYS1:` | `NSystemHandler` | OAL system control: SRAM/EEPROM/WDT/power/restart/APIX2 stat |
| `SUB1:`, `SUB2:` | `NSubCpuHandlerSPA` — paired UTF-16 blocks: `I2CCMDRCVEVNT`+`SUB1:`+`ComThread_01`, `USBCMDRCVEVNT`+`SUB2:`+`ComThread_02` | sub-CPU lanes — `SUB2:` matches `SUBCPU_SCIF` (`Prefix=SUB`, `Index=2`) in the [driver registry](driver-registry.md) ✔ closes the W3 wiring gap at the M-CPU side; the paired event names say what rides each lane (an I2C- and a USB-command receive path — physical mapping open) |
| `IPC1:` | `NSubCpuHandlerSPA` (`ComThread_03/04`, `IPC_RECV_EVT_01/05`) | IPC link to another core (R-Car? — open) |
| (LVDS) | `NSubCpuComThreadLvds` / `NSubCpuDeviceLvds` | third sub-CPU lane over LVDS; device name not in strings (open) |
| `XBC1:` | `NBTManagerHandler` ("DeviceHCI is not Open", "I/F version mismatch for HCI") | Melco BT stack HCI/manager interface |
| `BTA4:` | `NBtAudioDeviceBtStack` / `NBtAudioDeviceSbc` | BT audio (A2DP/SBC) stack device |
| `RFT1:` | `NBTManagerDeviceStateThread` area | BT RFCOMM/serial transport (*) |
| `COM4:` | `NBtDunHandler` — does `ActivateDevice(Drivers\BuiltIn\BT_DUN)`, sees `Bluetooth_DUN`/`modem` | BT DUN virtual COM (runtime-activated driver!) |
| `IPD1:`, `FIP1:` | `NAppleDeviceHandler` (`NApd*`, ADCL sequencer) | Apple accessory driver interfaces (iPod device / iAP pipe) |
| `DVD1:` | `NDiskHandler` (`ProcessMechaStatus`, CDMecha classes) | CD/DVD mechanism |
| `DSK2:`,`DSK3:`,`DSK5:` | `NFileHandler`/`NFileVolumeDevice` (`OpenPartition`, `SearchPartitionName`) | volume/partition handles for the file service |
| `DRF1:` | `NBackupHandler` (`InitNorInfo: IOControl(DRF_GET_DEV_INFO)`) | backup-area NOR device ("BKSYSERR" log tag) |
| `FMD1:`, `sFMS1:` | `NFMMHandler` (tuner thread, `NFMMSetPLLThread`) | FM-multiplex tuner device/system |
| `TMC1:` | `NTMCHandlerSubCpu` (via `NSubCpuHandler`) | RDS-TMC tuner behind the sub-CPU |
| `BCO1:` | `NBeaconHandler` (`NUTMSRecvDataFunc`!) | UTMS roadside **infrared beacon** receiver (one of the channels of Japan's VICS) |
| `ETC1:` | `NETCHandler` (toll info, buzzer) + `NETCDeviceDsrc` | ETC toll unit, ETC-over-DSRC variant |
| `MLB1:` | `NMostHandler` (`StartMostHighProtocol`, "MLB not found") | MOST bus interface ("MOST Logic Box") |
| `MON1:`, `LVS1:`, `DTD1:`, `CMU1:` | `NMonitorHandler`/`NMonitorHandlerSPA` (`CMU_DIST_PARAM_REAR_CAMERA_EVENT`, HDCP auth, signal auto-detect) | external video input chain: monitor/LVDS input/DTD device/camera unit |
| `SPU1:`, `ICC1:` | audio player out (`SPU_CHANNEL`) / `NSoundHandler` area | **W6**: `SPU1:` = media-engine compressed-audio output (inside the `NAudioPlayerDeviceDShow` string block, `Compress Audio Output`; buffers tuned by `SPUWorkOutputOffset` in `default.hv`), `ICC1:` = codec-control device behind the `NSOUND_FUNC_*ICC*` set — table + counts in [media & graphics §Audio](../media-graphics.md) |
| `WID1:`, `WID2:`, `WOD1:` | `NSoundHandler` wave paths (near "Voice Input"/"DVD Input"/"Compress Audio Output" labels) | **W6**: wave-in/out endpoints; labels decoded (`WID1:`="Voice Input" ASR/HFP capture, `WOD1:` carries the logical-bus out labels) — [media & graphics §Audio](../media-graphics.md) |
| `vGPS1:` | `NGPSDataReceiver` | **virtual GPS** device: raw ephemeris/iono/fw aggregated and rebroadcast |
| `TPL1:` | `NTouchPanelSharedMemMng` (`Shared mem open error`) | touch panel, via shared memory + `EventObjectTouch` |
| `RCD1:` | `NRmtCtlHandler` (+TouchPanel) — device class `NRmtCtlDeviceSubCpu`: fed from the SH core | remote-control (Sensus poppad/keypad + steering-wheel keys); app-side routing incl. the voice key → [AndroidAuto §voice key](AndroidAuto.md#steering-wheel-voice-key-assistant-end-to-end-2026-12-30) |
| `UIO1:` | `NInternetNetworkAdapterThread` (`IOCTL_NDISUIO_REQUEST_NOTIFICATION`) | NDIS user-I/O: adapter change monitor (sees `BTCENDIS1`) |
| `DIG1:` | `NDiagHandler` | diagnostic device (`DIAG_DEVICE_NAME` from the handler info table) |
| `SRD1:` (*) | near `CarSigHandler`/BT SPP | **W6: not audio, not CarSig** — the `NSensorHandler` sensor-data device: labels `SRD_RecvEvent`/`SRD_TemperatureEvent`/`SRD_Gyro_TemperatureEvent`/`SRD_STORE_DATA` ([media & graphics §Audio table](../media-graphics.md#audio)) |

Device names are **not hardcoded everywhere**: `DIAG_DEVICE_NAME`, `TMC_DEVICE_NAME`, `NHND_INFO_ID_DIAG_TBL` strings show they're resolved from the `NHandlerInfo::info_table` (NSystemInfoLib) — a per-deployment table.

## Bluetooth / media / connectivity flows

What actually transits this process, from the codec + stack + cache trio:

- **Bluetooth — all of it.** Sole `BTAPI4` client: hands-free calls (HFP + `MELCO_BTHF_RegisterCodecs`/codec negotiation/audio-link), AVRCP playback + browse, phonebook (PBAP pull, vCard), SMS (MAP incl. MNS push), OPP **server** (file push into `XCBOP_SetBTInboxPath`), SPP, DUN, plus radio-level management (`QoSSetup`, `AFHChannelMap`, link policy). CSR chip patches in ROM ([media-graphics](../media-graphics.md#audio)); protocol layer likely `xBtProt.dll`. **No WLAN stack here** — Melco in this binary = BT stack + speech codec, not Wi-Fi; Wi-Fi association lives elsewhere (WSCF?), this process only sees adapters via NDIS uio + `NotifyUnicastIpAddressChange`, and relays CarPlay Wi-Fi connection info from iAP (`ADCL_iAP1_AplReceiveWiFiConnectionInfo`).
- **Internet lane:** `NInternetConnectHandler` dials through five RAS devices (`NInternetVPNRasDevice`, USB modem, CDC-ACM, telephone dial, BT DUN) + PDP/i-mode events (Japan DCM heritage), and it manages **firewall state** via WFP (`FwpmFilterAdd0/…ProviderContext…`) — one of **two** filter-engine clients: this process is a *pinhole manager* (per-connection IP/port permits, zero callouts — [fwpuclnt report](fwpuclnt.md)); the platform's named default-deny policy (`CommFW`, 70 filters) belongs to `CommManager.exe` ([Connectivity §CommManager](../connectivity.md#commmanager)).
- **Media engine:** the audio/video player runs *here*: DirectShow graphs (`NAudioPlayerDeviceDShow{,Wav,Aac,Flac,Mp4}`, downmixer filter, `IID_StreamingSourceFilter`), source filters registered at `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\{AndroidAuto,IPodCarPlay}`, DLNA filter set (`CLSID_DLNASourceFilter`, cache-empty event handling), file parsers (ID3v1/v2, WMA/AAC/FLAC/MP3/WAV header analyzers), `StreamCache`/`SPCache` prefetch (the same cache `DLNASourceFilter.dll`/`StreamingSourceFilter.dll` consume — this process primes it via `NAudioPlayerStreamCacheWrapper`). iPod/iAP is the dominant import family (772): full `NIPod*` object model + `NAppleDeviceHandler` source tree with ADCL sequencer (iAP1/iAP2), EAP session strings (`ResStartExternalAccessoryProtocolSession`), HID transport (`NApdUSBTransportConnectionEHID`), and `iAP2 CarPlay Success` logging.
- **Melco DCWP codec:** `MelDcwpEnc*`/`MelDcwpDec*` bound to `NSoundEncodeThread` (`NSOUND_ENC_EV_ID_ENCODE`, `NEncodeRequest`) — a proprietary **speech** codec; candidates: HFP-side processing or voice-log compression [open].

## Named touchpoints

- Named events / IPI domains: `NSUBCPU_RCV_EVENT_NAME_2` (the `EVENT_NAME_2` from the W3 census — a sub-CPU channel-2 receive event; note `ComThread_01..04` + `IPC_RECV_EVT_01/05` companions), `Becon_Driver_Notify_Event_Name` [sic], `BCO_Request_OK_Event_Name`, `NBTOBJ_OPP_CONNECT_EVENT_NAME`, `NBTOBJ_OPP_DATA_EVENT_NAME`. All `*_EVENT_NAME` values read as **config-supplied names** (actual object names assembled at runtime) [open].
- Files/registry paths: `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\{AndroidAuto,IPodCarPlay}`; per-handler cyclic logs `LS_{SYS,SCPU,DISK,BTA,BTM,BTS,BTO,BTD,TMC,TEL,SND,MON,MOST,GPS,SNSR,CASG,DSRC,ETC?,IPN,INT,USBS,USBM,USBB,RCON,SIR,SIRE,VID,VPN,TEL}.LOG` + data logs `LS_TMC.DAT`, `LS_TPEG.DAT`, `LS_SNI.DAT` (via `NFixedCyclicLogFile`); source banner `C:\SPAIHU\M-CPU\NEventWatcher\src\NAppleDeviceHandler\…`; `Drivers\BuiltIn\BT_DUN` (runtime-activated).
- Shared memory: touch panel stream via `NTouchPanelSharedMemMng`/`NProcSharedMemory`; oversized NEvents spill to shared memory as everywhere on the bus ([ipc-buses](../ipc-buses.md)). No `PhysicalMemory.dll` usage here (unlike GraphicsLib/DIMManager).
- Myth-busting: **`CPMS:` is not a device path** — it is the GSM AT command `+CPMS` (message-storage selection), parsed by `NTelephoneHfpDevice::ParseAtCmdCpms{,Supp}` (memory-capacity fields `pcTotalMem1..3`); companion strings `AT+CPMS=?`, `+CPMS:` [analysis].

## Data-flow edges

- **In:** ~25 stream devices (table above: OAL `SYS1:`, sub-CPU `SUB1:/SUB2:/IPC1:`/LVDS, BT stack `XBC1:/BTA4:`, Apple `IPD1:/FIP1:`, disks/mech `DVD1:/DSK*:`, NOR backup `DRF1:`, tuners/receivers `FMD1:/TMC1:/BCO1:/ETC1:`, MOST `MLB1:`, video-in `MON1:/LVS1:/DTD1:/CMU1:`, audio devices, input `TPL1:/RCD1:`, GPS `vGPS1:`, diag `DIG1:`); BT stack callbacks (`BTAPI4`); AT-command responses over HFP; DShow graph event calls; NDIS/RAS/IP-change notifications; WFP engine sessions.
- **Out:** the NEvent bus — `NEventTransmitter`/`PostEventByProcBit` with the entire NDeviceLib event vocabulary above. Consumers (NDeviceLib import counts): `HMIManager.exe` (300), `Navi_Main.dll` (186), `VehicleFunction.exe` (14), `CPManager.dll`, `HMIFacadeLib.dll`, `CamEvRecv.exe`, `GestureLib.dll`, and the Qt layer via `QtVictoriaIF.dll` ([import-graph](import-graph.md)). Also: wave audio out (`SPU1:/ICC1:/WOD1:`), formatted/defragged volumes (FATUTIL), backup areas (NOR/SD), `LS_*.LOG` telemetry, diag-control responses (incl. APIX2 status toward [DIMManager](DIMManager.md)).
- **Peers:** `xBtProt.dll` (BT protocol stack), `BTSourceFilter.dll` (BT audio DShow sink for media apps), `BTCENDIS.dll` (BT PAN adapter `BTCENDIS1`), `DLNASourceFilter.dll`/`StreamingSourceFilter.dll` (stream cache consumers), `DTDVideoRenderer.dll` (DTD1: video path), `lpcd.dll`/`iccom_if`/`cpucom` lanes for `NDsrcLpcpConnectEvent` (cf. [NDeviceLib](NDeviceLib.md) transport chain).

## Key strings of interest

(string/table extracts allowed per [policy](../legal.md); offsets = RVA-ish file-mapped positions, UTF-16 noted)

| String | Where | Why it matters |
|---|---|---|
| `NSystemHandler::NSystemHandler Can not Open Device(SYS1:)` | ASCII | `SYS1:` owner proof |
| `NSystemHandler::DiagCtrlGetAPIX2Status(){IOControl(SYS_GET_INAP375T_STAT)}` | ASCII | the APIX2/INAP375T status broker (cluster link) |
| `SYS_SET_WDT` / `SYS_CLEAR_WDT` / `SYS_POWER_OFF` / `SYS_HOT_RESTART` / `SYS_WARM_RESTART` | ASCII | watchdog + power control all ride `SYS1:` through this process |
| `NSUBCPU_RCV_EVENT_NAME_2` | UTF-16 | the `EVENT_NAME_2` from W3 — sub-CPU receive lane |
| `SUB2:`+`USBCMDRCVEVNT` / `SUB1:`+`I2CCMDRCVEVNT` / `IPC1:` near `ComThread_01..04` | UTF-16 | sub-CPU multi-lane (two `SUB<n>:` lanes, each with its command-receive event name + IPC + LVDS) |
| `C:\SPAIHU\M-CPU\NEventWatcher\src\NAppleDeviceHandler\…` (97 source paths) | ASCII | own source tree: `ADCLSequencerAccess/NApdADCLAccessor.cpp`, `Communication/NApdConnectionManager.cpp` — M-CPU build |
| `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\IPodCarPlay` / `…\AndroidAuto` | UTF-16 | platform codename VICTORIA4 + CarPlay/AA source-filter registration |
| `%010lu [ADCLS] iAP2 CarPlay Success` | ASCII | iAP2 CarPlay session established on this side |
| `+CPMS:` / `AT+CPMS=?` + `NTelephoneHfpDevice::ParseAtCmdCpms…` | ASCII | the `CPMS:` string = HFP AT command, not a `CPM*:` device |
| `NBtDunHandler::OnActivateDevice() ActivateDevice` + `Drivers\BuiltIn\BT_DUN` | ASCII | this process `ActivateDevice()`s a driver at runtime — dynamic driver activation exists |
| `L: [MMOSTHandler::StartMostHighProtocol] FindFirstDevice MLB not found.` | ASCII | MOST bus handler (`MLB1:`) |
| `NBeaconHandler::NUTMSRecvDataFunc NUTMSDataEvent:UTMS_ZUKEI_2 Create fail` | ASCII | "Beacon" = UTMS IR traffic beacon (`ZUKEI` = 図形, "graphic") |
| `NDsrcDevice::GetNexusStatus` / `GetCardStatus` / `SetEtcUnitInfo` | ASCII | DSRC unit + ETC card state → `NDsrc*` is the online/tolling channel |
| `NBTManagerHandler::StartHandler I/F version mismatch for HCI` | ASCII | `XBC1:` = BT stack HCI interface |
| `NInternetNetworkAdapterThread : … CreateFile NDISIO failed` + `BTCENDIS1` | ASCII | adapter monitor incl. BT-PAN |

## Homebrew notes

- **Everything the UI knows, this process publishes.** The EventID/funcId space apps consume is *defined* by the event classes imported here; combined with `NSubCpuHandlerProxy`'s `UnKnown EventID` logging trick ([NDeviceLib](NDeviceLib.md#homebrew-notes)), a test subscriber can dump the live event stream of the whole car from the bus side — this process is the source of the stream, and the bus is ACL-free at transport level ([Security](../security.md#process-level-access)).
- **Diag control surface:** `NDiagSystem::DiagControlSync` (as DIMManager does) reaches every handler's `DiagControl` here — including `DiagCtrlGetAPIX2Status` and per-handler `DiagControlSetDebugMode/DebugParam` (FMM, Beacon, … have explicit handlers). Cheapest read-only probe available to third-party code; ACL enforcement beyond name knowledge = runtime question (same open experiment as FDB).
- **Danger list:** `SYS1:` exposes `SYS_SET_WDT`/`SYS_CLEAR_WDT`/`SYS_POWER_OFF`/`SYS_HOT_RESTART` and SRAM/EEPROM read/write — any homebrew that opens `SYS1:` can perturb the watchdog or system-info SRAM. Treat as read-only territory.
- **Bluetooth apps:** BTAPI4 is the whole stack and this process is its only client today; a homebrew binding BTAPI4 directly shares the single stack instance — expect pairing/profile contention; the sanctioned route is subscribing the `NBT*` events or driving this host via diag.
- **Media metadata:** ID3/playlist DB construction and file analysis live here — the natural injection point for richer media metadata is upstream (files), not the UI layer. The `LS_*.LOG` cyclic logs are ready-made protocol capture (find their directory at runtime).
- `BT_DUN` shows **runtime `ActivateDevice()` is used in production** — a lever to remember for driver experimentation.

## Open questions

1. **Launch mechanism:** `NEventWatcher` appears in neither `default.hv` nor any plaintext config in `files\` (grep 2026-12-28). Who starts it — `Startup.exe` with a compiled-in/APS table? Check `Startup.exe`/`StartupLib` deep pass or runtime snapshot.
2. **Sub-CPU topology:** `SUB1:`+`SUB2:` (SCIF), `IPC1:`, and an LVDS thread — which cores terminate where (SH-4 vs R-Car)? Cross-check [hardware-storage](../hardware-storage.md) LVDS wiring; find the LVDS device name (runtime `CreateFile` trace).
3. **Melco DCWP codec use:** HFP-side or voice-log compression? (Trace `NSoundEncodeThread` inputs.)
4. Active vs dormant families **on this EU unit**: are FMM/BCO(UTMS)/ETC/DSRC/RACS handlers merely resident (no device → error-log loop) or gated by `NHND_INFO` table? Runtime: watch for `can't open` logs per handler. (Now resolved for Japan: VICS is live there per field report above — this question is EU-scoped.)
5. **RESOLVED 2026-12-29 (W6):** `SPU1:` = media-engine compressed-audio out (`NAudioPlayerDeviceDShow` block), `ICC1:` = codec-control plane of the 22-command `NSOUND_FUNC_*` surface, `WID*/WOD*` = wave endpoints, **`SRD1:` = sensor-data device (`NSensorHandler`), not audio** — token/label table byte-verified in [media & graphics §Audio](../media-graphics.md#audio) (tokens are UTF-16-only; the earlier "misses" were ASCII-only greps). Residual: functional detail of ICC beyond the command set.
6. **RESOLVED 2026-12-29 (W5):** WFP usage = per-connection permit pinholes (single installer 0x286DE8: provider-context + filters at layers 0x1002/0x5003, teardown 0x2879F0); policy store ships empty and third-party blocking is CommManager's `CommFW` territory, not this process's → [bfe](bfe.md)/[fwpuclnt](fwpuclnt.md). Residual: which handler triggers the pinhole path (function table 0x7CBB30) + live filter dump *(runtime)*.
7. Why the EXE exports 30 `NIPodTList` template helpers (and nothing imports the EXE).
8. `GraphicsLib`/`FontLib` Arabic text draw in a device host — which feature? (Candidate: BT phonebook or monitor-OSD composition on behalf of `NMonitorHandler`.)
9. SWDL-bank copy: verify byte-identical to RAMIMAGE copy (index lists same sha prefix — confirm during next inventory pass).
10. `NEventQueue` on-wire layout — **static answer 2026-12-30** → [NEventBaseLib § Wire structures](NEventBaseLib.md#wire-structures); this process remains the place to *cross-check* it at runtime.

## Evidence log (dated, append-only)

- 2026-12-29 — `ZUKEI` = 図形, "graphic": the "simple graphics" of **VICS**, Japan's traffic-information service ([vics.or.jp](https://www.vics.or.jp/en/structure/display/)) — not "jam". Observed popping up while driving in a Japanese-market V90 (IHU 3.2) [field: daifuku-labs, owner's observation — no log or photo]. The UTMS infrared beacons are one of VICS' broadcast channels, not a precursor to it. Corrected the vocabulary gloss, the `UTMS_ZUKEI_*` label and the `BCO1:` row; scoped the dormant/live claim by market (dormant on this EU dump, live in Japan) — from PR #1.
- 2026-12-28 — coordinator spot-check (independent re-grep of the RAMIMAGE image): `SUB1:`/`SUB2:`/`IPC1:`/`XBC1:`…`DRF1:` present UTF-16-only (ASCII zero); `SUB2:` sits in one block with `USBCMDRCVEVNT`+`ComThread_02`, `SUB1:` with `I2CCMDRCVEVNT`+`ComThread_01` (device-map row corrected accordingly — an earlier reconstructed `SBCMDRCVEVNT` form does not exist); `NSUBCPU_RCV_EVENT_NAME_2` ✓; `SYS_GET_INAP375T_STAT` ✓; `+CPMS:` ✓; bank-wide importer sweep confirms `NEventWatcher.exe` is the sole non-`btapi4.dll` importer of `BTAPI4` ✓.
- 2026-12-28 — first report. pefile census: 3,592 imports/20 DLLs (NDeviceLib 2,274 bucketed above), 30 exports (template helpers), link time 2019-02-07; ASCII+UTF-16LE sweep (16,739 + 2,146 strings); class-prefix histogram → device-handler-host verdict; `SYS1:` ioctl set (15 `SYS_*`) incl. `SYS_GET_INAP375T_STAT`; device-handle map (~25 devices, owner-class adjacent strings); `CPMS:` = AT command myth-bust; `NSUBCPU_RCV_EVENT_NAME_2` identified; sole-consumer checks (BTAPI4/Melco/FATUTIL) across 407-module bank; peers via NDeviceLib import counts; no launch entry in default.hv.

## Retractions

- 2026-12-29 — `ZUKEI` is 図形 ("graphic"), not "jam"; the UTMS infrared beacons are a VICS broadcast **channel**, not a VICS precursor; and VICS graphics are **not** dormant on Japanese-market units — the blanket "dormant-but-present" was true only of this EU/Swedish dump. Corrected from community PR #1 (daifuku-labs, JP V90 owner).
