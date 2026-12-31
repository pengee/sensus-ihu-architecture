# Module report: `AndroidAuto.exe` + `AndroidAutoAdapter.dll` (phone-projection host)

**Status:** analyzed (full string/import census both binaries, ordinals resolved against shipped DLLs, targeted IDA on the adapter; no deep disassembly pass needed for this scope)
**Buckets:** connectivity / media-graphics / app-platform — **Present in:** `\SD2\APL` root only (FAT p3 carve) — **not** in RAMIMAGE/SWDL banks (verified: `find` over `out/*/modules` 2026-12-28 → zero hits; corrects the tasking note that a copy sits in `out/RAMIMAGE/modules/`)
**Evidence base:** local `ihu-dump-analysis/fatout/AndroidAuto.exe` (1,719,808 B, sha256 `da785bdc1b90…`) + `fatout/apl/AndroidAutoAdapter.dll` (1,205,760 B, sha256 `e096e44d4b897b1f…` per `fatout/apl/manifest.json`); both linked 2020-01-27 (PE timestamp 1580153699/1580153615, ARMV7). Supporting images analyzed for cross-checks: `out/RAMIMAGE/modules/AAPSourceFilter.dll` (59,904 B, sha `a46a8fab2b87`, linked 2015-12-14), `aoap.dll` / `aoap_class.dll` / `iPodAtc.dll` / `iPodAtcWrapper.dll`, `Startup.exe`, `default.hv`/`user.hv`, `initDB.dat`, `NATIVE_MANIFEST.ini`. `libeay32.dll`/`ssleay32.dll` exist at the APL FAT root (listing `w7_install/apl_files.txt`, 1,232,896/275,968 B) and were re-carved this pass to resolve ordinal imports — the ordinal→name table below comes from those exact DLLs. Every quoted string below was byte-verified in the named file (ASCII/UTF-16LE, count stated); in-image source banners: `C:\SPAIHU\M-CPU\AndroidAuto\src\…` (OEM glue) and `C:\WorkSpace\FSI\Sunflower00.73.00.02_M-CPU\M-CPU\AAP_Rcvlib\…` (protocol library).

## Role

The IHU-side **Android Auto receiver**, split in two: `AndroidAuto.exe` is the platform app (HMI/IPI/FDB integration, state machine, sensor/audio arbitration) and `AndroidAutoAdapter.dll` is the transport+media engine (USB AOAP driver client, TLS, protobuf protocol stack, video/audio pipelines). Together they implement **Google's accessory protocol ("AAP") with the official GAL receiver API** — `GalReceiver` is instantiated in the adapter (2× u16) and the app registers services on it (`registerService][SensorSource / InputSource / BluetoothEndpoint`, ASCII n=1 each). The protocol library is the same Google **receiver-lib** whose log tag `<AAP_RCVLIB>` appears 4× in the adapter; its generated message schema (`.\src\protos.pb.cc`, n=1) is embedded in **both** binaries — this is the modern *wireless-era* AA protocol (2019+ vocabulary), present even though this build only ships the USB transport (see §Wireless).

`Startup.exe` launches it: `\SD2\APL\AndroidAuto.exe` + `AndroidAuto_StartEvent` (both UTF-16, n=2 each in Startup.exe) — same launch pattern as the other APL apps; the process names it uses on the buses are `NEvQueAndroidAuto.exe`/`RNCommMgr_ANDROIDAUTO.EXE`/`IPI_AndroidAutoExtIFAndroidAuto` (u16, NSystemInfoLib.dll). [analysis: string census + pefile]

## Architecture

```mermaid
flowchart LR
    P["Android phone (USB, accessory mode)"] <-->|"AOAP bulk pipes / vendor requests"| DRV["aoap.dll (AOAP-01.02.13) + aoap_class.dll — AOA1: device"]
    DRV <-->|"Read/WriteFile + IOCTL_AOA_* + AOA_*_EVENT"| AD["AndroidAutoAdapter.dll (in AndroidAuto.exe process)"]
    MFI["MFi auth chip (iPodAtc.dll, I2C)"] <-->|"challenge / signature / certificate regs"| AD
    AD <-->|"TLS 1.2, memory-BIO, client cert + manual chain verify"| P
    AD -->|"protobuf 'AAP' channels (control/UI/audio)"| APP["AndroidAuto.exe (app/state)"]
    AD -->|"H264 → shared 'ScreenData' Buf+Mutex+Read/WriteEvent"| SF["AAPSourceFilter.dll (DShow source, media engine)"]
    SF --> DEC["DecoderFilterH264.dll → renderer (NEventWatcher media engine)"]
    AD -->|"waveOut: media + guidance"| AUD["IHU audio devices"]
    AD -->|"waveIn: mic uplink (echo cancel, VR)"| AUD
    APP <-->|"IPI (HMI/BT/Diag/ResourceManager) + FDB 'ANDROIDAUTO' + NDeviceLib events"| BUS["NEvent bus / HMIManager / BT.exe / Diag.exe / RSM"]
    APP -.->|"media metadata only (DIM update events)"| DIM["DIM cluster zones via Chart/HMIManager"]
```

## Interface

### `AndroidAutoAdapter.dll` exports (20 — the C API the exe binds)

`AndroidAutoAdapter{Initialize,InitializeLogger,Connect,Disconnect,Terminate,StartTransportThread,SetVideoFocus,AudioInputStream,AudioOutputStream,UIStream}`, `AndroidAutoOutputLog`, `AndroidAutoVidPlayStatusEvent`, `AndroidAutoVidPlayErrorEvent`, `{Register,Deregister,Check,Disable}AOAPDevice`, `GetAOAPDeviceInfo`, `{Enable,Disable}Netlog`. All 16 are imported by `AndroidAuto.exe` [analysis: import table]. `UIStream` is the video-channel handle (StreamSetup/Started/Teardown log family, u16).

### `AndroidAuto.exe` — 2,783 imports / 14 DLLs

| DLL | N | Reading |
|---|---:|---|
| `NDeviceLib.dll` | 1,633 | full SPA-app framework vocabulary — same Japan-market boilerplate as the NEventWatcher report (NSiriusRadio ~169, NIPod ~164, NDsrc ~127, NFMM/NTMC/NETC/NUTMS/NRACS present in import table but no AA code path references them). AA-relevant slices: `NUsb*` 38 (storage/hub/over-current/unknown-device events), `NVid*` 38 + `NMultimedia*` 20 (playback status/error plane), `NBt*/NBTM*` ~90, `NSound*` 49, `NMulti*/NBluetooth*` ~60 |
| `IPILib.dll` | 745 | `IPI_AndroidAutoExtIF` + `IPI_AndroidAutoRequestEventReceiver` (implements the ANDROIDAUTO IPI domain, see [event catalog](ipi-event-catalog.md#androidauto)); `IPI_HMI*` device-status notify/reply pairs (USB storage ×2, SD, iPod, **MTP**); `IPI_Navi*` (position/cruise — nav data for the phone); `IPI_BTReplyEventReceiver`; `IPI_ResourceManager*` (screen resource arbitration); `IPI_ExternalInterface`, `IPI_RequestDataReset/Backup` |
| `UICommonLib.dll` | 106 | FDB service base (`UserInterfaceCommon` 53, `UI_FunctionDBQueue` 9), `UI_BackupManager` 13 (pairs/certs survive reflash), `UI_ProcSharedSyncMemory` |
| `COREDLL.dll` | 82 | includes **CryptoAPI**: `CryptAcquireContext/DeriveKey(CALG_AES_256)/SetKeyParam/Encrypt/Decrypt/CreateHash` — local at-rest crypto (§Certification) |
| `RNCommLib.dll` | 35 | Resona app-framework (parts addressing, `ResonaCmdEvent`) |
| `NStandardLib.dll` / `NEventBaseLib.dll` | 65/27 | threads, cyclic log (`UI_AAP.LOG` in the adapter), NEvent base |
| `NStorageLib.dll` | 26 | file/partition/media-status events (mount watching) |
| `LIBEAY32.dll`/`SSLEAY32.dll` | 13/11 | ordinal imports — the app itself holds a TLS1.2 client context (see §Certification) |
| `AppSettingLib.dll` | 11 | APS reads: `GetVehicleType`, `GetVINCurrent`, `GetSteeringWheelPosition`, `GetNightMode`, `GetiPodModelName` |
| `EBLib.dll` / `NSystemInfoLib.dll` | 10/3 | UICommon strings, version info |

Export count 74 = RNApp/RNThreadEventHandler template helpers + `NIPodTList` instantiations — linker artifact of the app template, same as NEventWatcher's 30 (nothing imports the exe).

### `AndroidAutoAdapter.dll` — 220 imports / 6 DLLs

| DLL | N | Reading |
|---|---:|---|
| `COREDLL.dll` | 103 | ordinals resolved vs ROM `coredll.dll`: `CreateFileW/ReadFile/WriteFile/`**`DeviceIoControl`** (the `AOA1:` + ATC driver clients), `CreateFileMappingW/MapViewOfFile` (ScreenData buffer), full **waveIn/waveOut** sets (audio), no `Reg*` imports |
| `NStandardLib.dll` | 42 | threads + `NCyclicLogFile` (`UI_AAP.LOG`, u16 n=1) |
| `LIBEAY32.dll` | 38 | ordinals → `TLSv1_2_client_method` is in **ssleay**; libeay side = `PEM_read_bio_{X509,PrivateKey}`, `BIO_s_mem/new/read/write`, `X509_STORE_new/add_cert/set_flags`, **`X509_verify_cert` + `X509_STORE_CTX_{init,set_chain,set_time,get_error}`**, `X509_get_subject_name`, `X509_NAME_get_text_by_NID`, `ERR_print_errors_cb`, cleanup family |
| `SSLEAY32.dll` | 23 | `SSL_CTX_new/use_certificate/use_PrivateKey`, `SSL_check_private_key`, `TLSv1_2_client_method` (ord 341), `SSL_{new,set_bio,set_connect_state,do_handshake,read,write,get_peer_certificate,get_peer_cert_chain,get_version,get_current_cipher,state_string_long}` — **no socket BIO: TLS runs over `BIO_s_mem`, i.e. pure byte-transform over the USB AOAP stream** |
| `NDeviceLib.dll` | 8 | **`NVideoPlayerSystem` only** (`LoadFile/Play/Stop/SetWindowSize/SetClipArea/UpdateDisplaySize`) — drives the media engine's DShow graph via NVid events, no DShow/ole32 imports here |
| `WS2.dll` | 6 | `socket/WSAStartup/closesocket/WSASendTo/htons/inet_addr` — **send-only UDP**, see §Strings |

## Phone link mechanics

### USB path (the one that works on this unit)

- The ROM driver `aoap.dll` (version string `AOAP-01.02.13`, u16 n=1) + `aoap_class.dll` implement accessory mode on the host USB stack: attach → `MakeBulkPipeErr`/`CreateAOAPPipe_MakeEP1/EP2` (bulk endpoints), AOAP enumeration as vendor-control sequence `AOAPAccessoryReq_0_Err … _7_Err` (= GET_PROTOCOL + five SEND_STRING (manufacturer/model/description/version/release/contact) + START, strings n=1 each), then `Accessory Mode !!` (u16 n=1). W6 context ([USB stack](../usb-stack.md)): `usbd.dll`'s own data section carries a baked-in table naming `S3ctlDrv.dll`, `VspmIF.dll`/`k.VspmIF.dll`, `aoap.dll` ahead of a function-pointer block — the device manager has first-class hooks for the accessory lane; and this AA path needs **no port flip** (the IHU is the USB *host* here — the `URS1:` function-mode flip is the CarPlay/iPod gadget direction, `usbehid.dll`/`ufnipod.dll`).
- The accessory is **registered per-phone** into the driver: adapter `RegisterAOAPDevice` (error family names `ERROR_BAD_DEVICE/AOAPTYPE…`) → driver keeps a persisted device list (`SetDeviceList_RegistryMaxErr`) plus a per-phone **error list** keyed by serial (`SetErrorList_SerialStrNullErr`) — i.e. the unit remembers which phones were accepted/blocked, keyed by USB serial number.
- Two admission gates, both registry-configured: **port whitelist** — driver `CheckSupportPort_NotSuppoertThisPort[%s]` (sic) with `SupportTopologyAddress`, mirroring app-side `AndroidAutoAppUSB::checkAndroidAutoSupportPort[in]` (ASCII n=1) — and a **serial-number check** after attach: `AndroidAutoAppUSB::notifyAOAAttach : check serialnumber.` (n=1). `AOAP.DLL SetEscapeList_wcstokFailedForVendorID[0x%02X].(%s)` shows a registry **VID escape list** (phones allowed despite VID rules).
- Transport events (all u16 n=1 in both driver and adapter): `AOA_DEVICEATTACH_EVENT`, `AOA_DEVICEDETACH_EVENT`, `AOA_AOAPCMD_COMPLETE_EVENT`, `AOA_AOAPCMD_DETACH_EVENT`, `AOA_DATA_RECV_EVENT`; the adapter opens the driver at **`AOA1:`** (u16 n=1) and tunes it with `IOCTL_AOA_SET_READ_FILE_TIMEOUT` (u16 n=1); driver IOCs also include `IOCTL_AOA_REGISTER/DEREGISTER/CHECK_AOAP_DEVICE`, `IOCTL_AOA_GET_AOAPCMD_RESULT`, `IOCTL_USB_DISABLE_DEVICE`, `IOCTL_USB_GET_DEVICE_INFO_EX`, `IOCTL_USB_GET_TOPOLOGY_ADDRESS`.
- **MFi accessory authentication in the AA stack:** adapter class `AndroidAutoAtcController` talks to the MFi auth coprocessor driver (`OpenAtcDriverHandle`, `DeviceIoControl(name=%s,cmd=%d)`) with the standard Apple auth-IC register dance: `kMFiAuthReg_ChallengeSize` → `kMFiAuthControl_GenerateSignature` → `kMFiAuthReg_SignatureData` → `kMFiAuthReg_DeviceCertificateData1/Size` (`WriteChallengeDataMFi` alone logs 10×). Those three strings plus `CreateSignatureMFi`/`CopyCertificateMFi` are the signature+certificate primitives the TLS layer consumes — **the same physical chip CarPlay uses** (`iPodAtc.dll` is a soft I2C master; `iPodAtcWrapper.dll` logs `CP connected port invalid!` — CarPlay's own path). This matches the AOAP v2 expectation that the head unit proves itself with the MFi identity [analysis: strings; exact protocol binding inferred].

### Bluetooth path (pairing/bootstrap only)

`AndroidAutoAppBluetooth` + the receiver's `BluetoothEndpoint` service: pairing methods registered as `BLUETOOTH_PAIRING_NUMERIC_COMPARISON/BLUETOOTH_PAIRING_PIN` (n=1), `registerCarBluetoothAddress` (the car's BT addr comes from AppSettingLib via `OnIPI_BTResponseGetBluetoothInfoEvent`). Pairing is *delegated* to the BT app: `startBluteToothParing : [IPI][RequestBluetoothPairing]` (sic, n=1) and `sendAuthData`; BT.exe answers back through the ANDROIDAUTO domain — connectivity.md already pins BT.exe sending `NotifyBluetoothPairingReady@IPI_AndroidAuto`. The app also handles the messy UX: if another phone is connected it asks the user (`[Chart][REQUEST_TO_CONFIRM_DISABLING_BLUETOOTH_DEVICES_EVENT]`, `isNeedConfirmDisablingBluetoothDevice : multiple Bluetooth connection`), and a `NotifyConnectUnknownDevice@IPI_AndroidAuto` event exists for foreign devices on the AA port [analysis: strings + IPILib catalog].

### Wireless (present in schema, absent in transport — proven)

The embedded protobuf schema contains the full wireless vocabulary — `WifiProjectionService`, `WifiCredentialsRequest/Response`, `BluetoothPairingRequest/Response`, `BluetoothAuthenticationData` (offsets 0xeee84–0xef000 region, ASCII n=1 each) — **but neither binary has TCP sockets** (exe: no WS2 at all; adapter: UDP-send only, see below), and no WLAN/hotspot request calls exist in the exe (WiFi sweep: only the three proto names). So this 2020 build is **wired-AOAP only**; the schema is shared/common, not a wireless capability claim. The only socket use anywhere is `ReportDataForUDP` (vftable string, n=1; IDA: `socket(AF_INET, SOCK_DGRAM)`, datagrams to fixed `169.254.123.15` ports **4000/4001**, 8+8-byte payloads, gated on a debug flag — string `169.254.123.15` n=1): a developer/telemetry report channel, purpose [open].

## Certification & auth model

- **Mutual TLS 1.2**: `TLSv1_2_client_method` (both binaries), client identity installed via `[Reciever][setClientCreds]` (n=1) and `SSL_CTX_use_certificate/use_PrivateKey` + `SSL_check_private_key`; the peer (phone) chain is verified **manually**: `X509_verify_cert` + store ctx + `Failed to add root certificate.` / `Invalid peer certificate name %s` / `Shutting down connection due to auth failure.` (adapter, ASCII n=1 each). TLS rides memory BIOs over the AOAP byte stream — `OpenSSL is the SSL implementation used in the receiver-lib.` (n=1 in **both** files).
- **Where the certs live:** inside `AndroidAuto.exe` itself — `AndroidAutoCertificateController` holds **three base64+AES blobs** (1,816 / 1,644 / 2,368 chars at file offsets `0x10e2d8`/`0x10e9f8`/`0x10f068`; content deliberately **not** quoted — they are the OEM accessory credential store) decoded via `decodeCertEncodeStr` (base64 → `cryptAES` with `CryptDeriveKey(CALG_AES_256)`, `KP_IV/MODE/PADDING`), with the AES password itself stored the same way (`getCertCryptPassword`). The three decrypted items are named in the log family: `[type=privKey]`, `[type=clientCert]`, `[type=rootCert]` (n=1 each) — accessory private key + client (accessory) certificate + trust-anchor root CA. A `setCertificateVerificationTime` call exists (`startAAPAuthentication` path) to work around RTC-not-set validation failures.
- This is the Google **accessory certificate** model: the phone verifies the head unit's certificate against Google's root; additionally the MFi chip signs challenges (§USB). Together: no way to be accepted by a stock phone **without** Google-issued credential material — a hard fact for any third-party host project.

## Projection protocol vocabulary (embedded protobuf schema)

Dumped from the adapter's `protos.pb.cc` string table (~0xecf40–0xf0500, ASCII, each n=1; identical schema compiled into the exe): services `MediaSinkService` (with `VideoConfiguration`/`AudioConfiguration`), `MediaSourceService`, `InputSourceService.{TouchScreen,TouchPad}`, `SensorSourceService.Sensor`, `BluetoothService`, `RadioService`/`RadioProperties` (+ full HD-radio zoo), `NavigationStatusService.ImageOptions`, `MediaPlaybackStatusService`, `PhoneStatusService`, `MediaBrowserService`, `VendorExtensionService`, `GenericNotificationService`, **`WifiProjectionService`**. Control messages: `AuthResponse`, `ServiceDiscovery{Request,Response}`, `ChannelOpen{Request,Response}`, `ChannelCloseNotification`, `PingRequest/Response`, `ByeByeRequest/Response`, `VideoFocus{Request,}Notification`, `AudioFocus{Request,}Notification`, `MicrophoneRequest/Response`, `KeyBindingRequest/Response`, `InputReport` with `KeyEvent.Key`/`TouchEvent.Pointer`/`AbsoluteEvent.Abs`/`RelativeEvent.Rel`, `InputFeedback`, `VoiceSessionNotification`, `CarConnectedDevicesRequest`, `UserSwitchRequest`, `BatteryStatusNotification`, `SensorRequest/Response/Batch/Error` with vehicle telemetry payloads `LocationData, CompassData, SpeedData, RpmData, OdometerData, FuelData, ParkingBrakeData, GearData, DiagnosticsData, NightModeData, EnvironmentData, HvacData, DrivingStatusData, DeadReckoningData, LightData, PassengerData, DoorData, TirePressureData, AccelerometerData, GyroscopeData, GpsSatellite(Data)`, plus `GalVerification*` test-suite messages (sensor/video-focus/audio-focus/input-inject/bug-report/screen-capture/display-information) and `GoogleDiagnosticsBugReport*`. [analysis: string table]
Framing/transport logs: `<AAP_RCVLIB> … routeChannelControlMsg/routeMessage … channel:%d payload(1/2)` hexdump logs (n=4), `Framing error: len=%lu framelen=%d` (n=1), `Sending unexpected message on channel %d`, a **decryption pipeline** stage (`Failed to enqueue into decryption pipeline!`, `Somehow, the decrypted data is larger than the ciphertext!`) between TLS records and channel routing, and protocol version printed via `%d.%d.%d`.
What the receiver registers on connect: sensors `LOCATION/SPEED/PARKING_BRAKE/GEAR/NIGHT_MODE/DRIVING_STATUS_DATA/ACCELEROMETER/GYROSCOPE` (full list n=1), keycodes `SEARCH/MEDIA_PLAY/MEDIA_PAUSE/MEDIA_PLAY_PAUSE/MEDIA_PREVIOUS/MEDIA_NEXT/ENDCALL`, `registerTouchScreen`, driver position, head-unit + identity info (`setHeadUnitInfo`, `setIdentityInfo` — from AppSettingLib: vehicle type, VIN, steering-wheel position).

## Video & audio to IHU surfaces

- **Video (proven chain):** adapter `AndroidAutoVideoPlayer::ScreenDataOpen` creates a named shared section + mutex + events — suffix strings `Buf`, `Mutex`, `OpenEvent`, `ReadEvent`, `WriteEvent` (u16 n=1 each) — i.e. a writer-produced ring of H.264 in the **AndroidAuto.exe** process. The media engine (NEventWatcher, sole holder of `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\AndroidAuto`, u16 n=1 — CarPlay's sibling key `…\IPodCarPlay` also n=1) instantiates the DShow source registered under that key: `user.hv` value `GUID C3521B89-7ADF-4D03-9071-336377305287` (u16 n=1) → `default.hv` maps friendly name `DefaultAAP H264 Source` (u16, `AAP H264 Source` n=2) to that GUID → **`out/RAMIMAGE/modules/AAPSourceFilter.dll`** (strings `AAPSourceFilter` n=19, `AAPH264Source` moniker, `ScreenBufferOpen`/`ScreenBufferGetReadPtr` n=2, `CreateFileMapping`/`MapViewOfFile` error logs) reads the shared buffer and outputs `MEDIASUBTYPE_H264` → `DecoderFilterH264.dll` → renderer. The CarPlay path is *not* this filter: its GUID `C524D951-…` maps to `DefaultSymbio H264 Source` (`Symbio H264` n=2) — a Symbio-authored filter.
- Screen arbitration: `AndroidAutoAppScreen` uses FDB (`[FDB][getVideoArea]`, `[FDB][requestVideoSetup]`, `requestApplicationScreenChange`, each n=1) + `IPI_ResourceManager::RequestResource/NotifyReleaseResource` (RSM) and toggles the adapter between `AndroidAutoVideoFocusModeProjected/Native` (n=1 each) — "projected" = AA frames fill the area, "native" = IHU content returns.
- **Audio (proven):** no DShow for AA audio — the adapter opens wave devices directly: two `AndroidAutoWaveOut` instances (`m_pWaveOutGuidance`, `m_pWaveOutMedia`) + one `AndroidAutoWaveIn`; setup logs print the full `WAVEFORMATEX` (`wFormatTag/nChannels/nSamplesPerSec/…`, u16 n=1 each) and `rtp_buffer_size`; only PCM is accepted on the media sink (`mediaCodecType != MEDIA_CODEC_AUDIO_PCM` → internal error, n=1). Mic path carries echo-canceler + voice-recognition ioctls (`IoCtrlStartEchoCanceler`, `IoCtrlStartServerVr`, narrow/wideband). Output rights are arbitrated via `IPI_HMIManager::GetSoundOutStatusWithMute` and Chart resource confirmations (`usageGuid:SPEECH usageMedia:SPEECH`). The exe models three logical streams (`AndroidAutoAppAudioStreamMedia/Guidance`, `AndroidAutoAppAudioStreamMic`, `AndroidAutoAppAudioVoiceSession`).
- **Cluster/DIM:** AA content reaching the cluster is **media metadata + notification/sound-area state, not video**. The exe defines `sAndroidAuto__DimMediaInfo`/`sAndroidAuto__MetaData` (RTTI) and posts `[Chart][NOTIFY_DIM_MEDIA_INFO_UPDATE_EVENT]` / `NOTIFY_DIM_VOICE_RECOGNITION_INFO_UPDATE_EVENT` (n=1 each, "Updating 4th tile and DIM"); `initDB.dat` carries the matching catalog items (`SOUNDAREA_ANDROIDAUTO_*` ×5, `NOTIFICATION_ENT_NEXT_…_DIMMEDIAUPDATE_ANDROIDAUTO`, `RET_ANDROIDAUTO_SELECTED`, all n=1–2). Reverse direction: `NotifyAndroidAutoSelectedFromDIMEvent` (n=4) = user picked AA on the cluster/pad. AA video itself is only decoded on the IHU panel; whether the FULL_APPSCREEN *image* lane ever shows AA frames is a HMIManager/DIM-side question — see proposed DIMManager edit below. [analysis: strings both sides]

## Platform integration surface

- **Launch:** `Startup.exe` → `\SD2\APL\AndroidAuto.exe`, `AndroidAuto_StartEvent` (u16 n=2 each). Native-app manifest identity (`NATIVE_MANIFEST.ini`, n=1): `applicationName=ANDROIDAUTO`, `applicationID=38`, `functionID=96`, `category=4` (Extra), `priorityPoint=50`, `minimumRequiredMemorySize=3`, `facade=0`.
- **FDB:** `ANDROIDAUTO` is one of the 25 whitelisted HMIManager client names ([ipc-buses](../ipc-buses.md#hmi-fdb-lane)); `initDB.dat` carries the AA function catalog (`cANDROIDAUTO_APP_APLID`, `cANDROIDAUTO_AUTHENTICATION_STATUS`, `cANDROIDAUTO_CALL_STATUS`, `cANDROIDAUTO_DIM_MEDIA_TYPE`, `cANDROIDAUTO_LAUNCH_RESULT`, `cANDROIDAUTO_FUNCTION_AVAILABILITY_STATUS`, `AUTH_ANDROIDAUTO_DEVICE`, `NOT_SUPPORT_ANDROIDAUTO`, `ANDROIDAUTO_IS_SUPPORTED`, `cHMI_ANDROIDAUTO_FUNC_SETTING`, `cANDROIDAUTO_PANEL_SPEC`, `ANDROIDAUTONAVI`, `setRouteByAndroidAuto` — n=1 each; navigation routes are pushed **to** AA via `IPI_Navi*` + `setRouteByAndroidAuto`).
- **IPI domain ANDROIDAUTO:** 15 classes per [catalog](ipi-event-catalog.md#androidauto) — `IPI_AndroidAutoExtIF`/`RequestEventReceiver` implemented here; senders `InformationSourceChange`, `NotifyBTAuthData`, `NotifyBTPairingComp`, `NotifyBluetoothPairingReady`, `NotifyConnectUnknownDevice`, `NotifyTouchEvent`; requests include `RequestStartAndroidAutoAuthentication` and `RequestDiagCommandToAndroidAuto` (Diag.exe ↔ AA lane: `OnIPI_DiagReplyDiagCommandFromAndroidAutoEvent` strings n=7 in Diag.exe — the GAL bug-report/diag channel).
- **HMIManager handshakes:** every USB/state transition is mirrored upward via `[HMIManager][NotifyApplicationStateEvent]` (dozens of call sites), plus `RequestAndroidDeviceInfoEvent`/`NotifyAndroidDeviceInfoUpdateEvent` (phone name/model for the UI), `NotifyMtpDeviceStatusEvent` pairs (MTP phones get the *not-supported* message instead), and Chart lifecycle events (`NOTIFY_USB_DISCONNECTION_EVENT`, `GET_CONNECTED_BT_DEVICE_INFO_EVENT`). Start UX strings exist in ~20 locales (`Starting Android Auto`, `Navigation via Android Auto`, `Media via Android Auto` — initDB.dat u16 families).
- **Lifecycle stats + backup:** `UI_AndroidAutoService::notifyLaunchStatus` maintains persistent counters `totalNumberOfAALaunches` / `totalNumberOfSuccessfulAALaunches` / `totalNumberOfNormalTerminations` (n=1 each) via `UI_BackupManager` (`Set name of backup-key`), and `OnIPI_RequestDataBackupEvent → NotifyBackUPDataFin` keeps the pairing store across swaps — initDB's `ANDROIDAUTO_AUTH_OVER`/`ANDROIDAUTO_PAN` items ride this lane.
- **Liveness:** `PingRequest/PingResponse` to the phone with timeout events surfaced to HMI (`notifyPingResponseTimeout`, `notifyTimeoutAoapCommandComp`, `notifyTimeoutAOAAttach`, `notifyTimeoutUsbAttach` — each n=1); `ByeByeRequest` handled cleanly.

## Steering-wheel voice key → Assistant, end to end (2026-12-30)

The steering-wheel *voice* button (and the phone key on the poppad) takes a fully static-proven path.
The short version: **the physical key is delivered by the SH core over the sub-CPU lane; HMIManager is
the single router; on the AAP wire the voice key is the `SEARCH` keycode.**

1. **Origin (SH core → bus).** [NEventWatcher](NEventWatcher.md) hosts the remote-control handler —
   `NRmtCtlHandler` (bus-registry id 8, device `RCD1:`; the device class `NRmtCtlDeviceSubCpu` says the
   events are fed **from the SH core over the sub-CPU lane**) — and republishes `NRmtCtlEvent`/
   `NKeyEvent`/`NRotaryCtlEvent` on the NEvent bus ([registry catalog](NSystemInfoLib.md): handler 8;
   event 8 default-routed to `TOM.exe`, event 9 dynamic-subscribe).
2. **UI dispatch (HMIManager).** `OnRmtCtlEvent code[%04X]` — HMIManager consumes the raw codes and
   re-publishes per-keycode over IPI: `IPI_HMINotifyRmtCtlEvent::Set(int keycode)
   ([IPI catalog](ipi-event-catalog.md)); AndroidAuto.exe implements the receiver side
   (`OnIPI_HMINotifyRmtCtlEvent keycode[%d(=%08X)]`).
3. **Selection arbitration.** While AA is the active projection (`notifyApplicationScreenStatus :
   AndroidAuto.`, `RET_ANDROIDAUTO_SELECTED`, gated by `EBSF_fAndroidAuto__getFunctionAvailability`),
   HMIManager calls the AA function **`EBSF_fAndroidAuto__notifyKeyEvent`** — the FDB/EBSF function bus,
   the same framework it uses for its *native* voice recognition (`EBSF_fVR__*…`, whose consumer is the
   in-HMIManager `VoiceManager` + VTN engine). The voice key is therefore never broadcast: the router
   picks one target — native VR or the active projection app. AA refuses the key unless its session is
   up (the guard pattern is spelled out in the DiPO twin: `notifyKeyEvent : m_status is not AUTH_DONE or
   START`).
4. **AA-internal hop.** `UI_AndroidAutoService::notifyKeyEvent` (the EBSF entry) → `NotifyKeyEvent`
   object (get/set + `DoAction` — posted into the app's event loop) →
   `AndroidAutoAppEventHandler::OnNotifyKeyEvent` → `AndroidAutoAppUserInput::notifyKeyEvent`
   (`[Reciver][reportKey]`; parses `type` + `press_type`) →
   `AndroidAutoAppController::notifyKeyEvent` → adapter.
5. **Wire (AAP).** At session start the head unit binds its keys with `KeyBindingRequest` — keycodes
   `SEARCH/MEDIA_PLAY/MEDIA_PAUSE/MEDIA_PLAY_PAUSE/MEDIA_PREVIOUS/MEDIA_NEXT/ENDCALL` (§projection
   protocol vocabulary); **voice/Assistant = `SEARCH`**. Each press is an `InputReport` carrying
   `KeyEvent{key, isDown, timeStamp}` (exe trace `[timeStamp=%llu, button=%d, isDown=%d]`) on the TLS
   channel — the phone starts Assistant.
6. **Return trip (voice session).** The phone opens/closes the session with `VoiceSessionNotification` →
   `AndroidAutoAppControllerCallbacks::voiceSessionNotificationCallback` →
   `AndroidAutoAppAudioVoiceSession` + `AndroidAutoAppAudio::requestAcquireResource`
   (IPI_ResourceManager `usageGuid:SPEECH` — `VOICE STATE_GAIN request get speech(mute:unmute)`), mic
   via `AndroidAutoWaveIn` ("Voice Input") with echo canceler + `IoCtrlStartServerVr` (§video & audio
   already covers the plumbing). Session status fans out:
   `internalUpdateVoiceRecongnitionStatus` → `UI_AndroidAutoService::updateVoiceRecongnitionStatus` →
   `[Chart][NOTIFY_DIM_VOICE_RECOGNITION_INFO_UPDATE_EVENT]` → cluster assistant indicator
   (`notifyDimVoiceRecognitionInfoUpdate` on the HMI side); UI queries ride
   `EBSF_fAndroidAuto__getVoiceRecognitionStatus`. STOP releases the resources.

**Homebrew corollary:** a third-party projection host needs exactly two handles on this lane — receive
`IPI_HMINotifyRmtCtlEvent` (or expose an FDB function the router calls) and publish selection state so
the router hands it the key — the same two surfaces OEM AA and DiPO use. What remains numeric: the
SWS-code → (native VR | projection app) decision table lives inside HMIManager's dispatcher; the
routing *structure* is strings-proven, the exact code values are IDA work (OQ 8).


## iAP/CarPlay boundary (where each projection stack terminates)

| Concern | CarPlay | Android Auto |
|---|---|---|
| Protocol host process | **NEventWatcher.exe** (M-CPU device host: `iAP2 CarPlay Success` log, ADCL sequencer, `IPD1:/FIP1:`) | **AndroidAuto.exe** (APL app process) |
| Wire | iAP2 over USB (`aoap` not involved) | AOAP bulk pipes via `aoap.dll`/`AOA1:` |
| Video source filter | `…SourceFilter\IPodCarPlay` → Symbio H264 Source (`C524D951-…`) | `…SourceFilter\AndroidAuto` → `AAPSourceFilter.dll` (`C3521B89-…`) |
| MFi chip | `iPodAtc.dll` under NEventWatcher's iPod stack | `AndroidAutoAtcController` → same chip (`iPodAtc`/wrapper) |
| CarPlay strings in AA binaries | — | `CarPlay` n=**1** in the adapter — one entry in a null-terminated name table (`Guidance/UI/Media/Voice/Microphone/CarPlay`, likely an audio-routing label), not a protocol path; `iAP` n=0, `carplay` n=0 in the exe [analysis: byte census + offset context] |
| `Communication.exe`'s role | phone-projection signalling (W5-B) | separate — AA never imports it |

So: **two stacks share the MFi silicon and the DShow registry layout, but are otherwise fully disjoint processes** — CarPlay traffic never transits AndroidAuto.exe and vice versa.

## Key strings of interest

(all counts byte-verified in the stated file; "u" = UTF-16LE-only)

| String | Where | Why it matters |
|---|---|---|
| `C:\WorkSpace\FSI\Sunflower00.73.00.02_M-CPU\M-CPU\AAP_Rcvlib\protobuf\…` | exe a, n=1 | vendor build of the Google receiver-lib (FSI/Sunflower = Fujitsu Ten lineage, cf. [NEventWatcher](NEventWatcher.md)) |
| `AOA1:` (u) | adapter, n=1 | the AOAP driver handle the adapter opens |
| `Accessory Mode !!` (u) | aoap.dll, n=1 | accessory-mode established in-driver |
| `AOAP-01.02.13` (u) | aoap.dll, n=1 | driver version |
| `kMFiAuthReg_SignatureData` (u) | adapter, n=2 | MFi auth-IC register access → accessory signature |
| `OpenSSL is the SSL implementation used in the receiver-lib.` | exe a + adapter a, n=1 each | receiver-lib TLS claim (both link OpenSSL) |
| `getCertCryptCertificateData : [type=privKey]` / `[type=clientCert]` / `[type=rootCert]` | exe a, n=1 each | the three-part credential store |
| `CryptDeriveKey(CALG_AES_256) error.` | exe a, n=1 | at-rest protection of the blobs |
| `\SD2\APL\AndroidAuto.exe` + `AndroidAuto_StartEvent` (u) | Startup.exe, n=2 each | launch mechanism (answers "who starts AA") |
| `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\AndroidAuto` (u) | NEventWatcher.exe, n=1 | engine-side registration; read there, never in AA binaries |
| `C3521B89-7ADF-4D03-9071-336377305287` (u) | user.hv n=1, default.hv n=2 | SourceFilter\AndroidAuto GUID → `AAP H264 Source` = AAPSourceFilter.dll |
| `<AAP_RCVLIB> … routeChannelControlMsg … channel:%d payload(1/2)` | adapter a, n=4 | channel router with payload hexdump logging |
| `169.254.123.15` | adapter a, n=1 | UDP debug-report destination (ports 4000/4001 in code) |
| `AndroidAutoAppUSB::checkAndroidAutoSupportPort[in]` | exe a, n=1 | per-port admission (pairs with driver `CheckSupportPort_NotSuppoertThisPort[%s]` u n=1) |
| `notifyAOAAttach : check serialnumber.` | exe a, n=1 | per-phone serial admission |
| `registerSensor(LOCATION/SPEED/PARKING_BRAKE/GEAR/NIGHT_MODE/…)` | exe a, n=1 | vehicle data exported to the phone |
| `BLUETOOTH_PAIRING_NUMERIC_COMPARISON/BLUETOOTH_PAIRING_PIN` | exe a, n=1 | SSP methods offered to the phone |
| `ANDROIDAUTO_PAN` | initDB.dat a, n=2 | tethering state item in the FDB catalog |

## Homebrew notes (for SensusAndroidAutoPlus et al.)

1. **What is reusable without Google credentials:** the *media plumbing* is fully local — `AAPSourceFilter.dll` + `DecoderFilterH264.dll` graph driven via `NVideoPlayerSystem` over a shared `Buf/Mutex/ReadEvent/WriteEvent` section is a documented-by-strings pattern; DiPO (Apple mirroring) and this AA path prove any APL app can project decoded H.264 into the media engine. Audio = plain waveOut with IPI sound-rights negotiation. Touch = `IPI_AndroidAutoNotifyTouchEvent` → `InputSourceService.TouchEvent` to the phone. A custom host can copy all of that.
2. **The hard gate is the phone, not the IHU:** stock phones require the TLS accessory handshake — mutual TLS 1.2 with a Google-signed accessory client cert (here `privKey+clientCert+rootCert` blobs in the exe) and, per AOAP v2, MFi challenge signing. No OEM-independent component in the dump mints or bypasses that; re-using the OEM blobs makes *this unit* impersonate a certified head unit (its cert/serial may already be Google-revoked-checkable — the phone's `ServiceDiscovery`/`Wireless` path decides, out of our visibility).
3. **Reuse vs rebuild:** compared to the Ford AutoKit dead-end, the OEM AA stack here is *conventional software* (OpenSSL 1.0-era + protobuf-lite AAP receiver + AOAP driver) — the protocol generation on this unit is **post-2019 wireless-era AAP** (proto message set matches Google's `protos.proto`/WAOA, not the 2015 `ppj`-era vocabulary; no `ppj`/projector strings exist: `ppj` n=0, `projector` n=0, `_aaos`/`_android` mDNS service strings n=0 in both binaries). A third-party host today still talks the classic `AccessAuto`-style handshake documented in the open-source head-unit world — and *can*, because AOAP VID/PID + string enumeration is standard and the IHU's driver accepts any accessory the AOAP spec recognizes (`aoap.dll` has no Google-side gate at attach; the gate is the TLS/AAP layer afterwards).
4. **Driver levers:** `aoap.dll` reads its policy from its device key (port whitelist `SupportTopologyAddress`, VID escape list, device/error lists, `ModelName`/`ManufacturerName`) — a homebrew could flip the port gate in the registry hive; runtime `ActivateDevice()` is known to exist in this OS ([NEventWatcher](NEventWatcher.md)).
5. **The AA app's state machine is a good map, not a dependency:** everything it does crosses either the adapter's 20-export C API or named IPI/FDB events; a custom host app registering its own FDB name + IPI ExtIF (or riding `ANDROIDAUTO`'s wake events like `NotifyAndroidAutoSelectedFromDIMEvent`) can reuse the HMI surfaces. The OEM process itself is unsigned-by-CRC like every other APL binary ([store chain](../store-install-chain.md)) — replacing `AndroidAuto.exe`/`Adapter.dll` on `\SD2\APL` is mechanically trivial; acceptance is decided by the phone.
6. **Debug channel already wired:** `<AAP_RCVLIB>` payload hexdumps + cyclic log `UI_AAP.LOG` + the UDP report to `169.254.123.15:4000/4001` (behind a flag) are ready-made observability for protocol experiments.

## Open questions

1. Exact shared-memory object **base name** for the ScreenData buffer (suffixes `Buf/Mutex/Open/Read/WriteEvent` are compiled; the prefix is runtime-supplied) — runtime snapshot or the `NVideoPlayerSystem::LoadFile` argument string would settle it.
2. What `ReportDataForUDP` sends (8+8-byte datagrams to `169.254.123.15:4000/4001`) and what flag enables it — telemetry to a dev tool on the phone? Follow-up in `sub_100D14E4`/callers.
3. Are the three credential blobs per-unit (unique accessory key) or a shared OEM image? (Compare a second dump; `ihu-emmc-dump` community captures make this feasible.)
4. `AoapType` enum values in `RegisterAOAPDevice` — does the unit register AOA1-only or AOA2 (iAP2-bootstrap) devices? AOAP v2 requires the iAP2 path through `iPodAtc`; driver strings show vendor-request (AOAP v1) only. [likely v1 + separate MFi auth, confirm in `aoap.dll` IDA pass]
5. `ANDROIDAUTO_PAN` (FDB): does tethering state actually traverse AA or only HMI? No PAN-related strings in the AA binaries themselves.
6. `mGalReceiver` GAL version/capability string exchange (`setHeadUnitInfo` content) — what the phone learns; only matters if impersonating.
7. `UI_AAP.LOG` + `DRV_AOAP.LOG` (aoap.dll, u16) locations on disk — find at runtime for the cleanest capture point.
8. HMIManager RmtCtl dispatch table: SWS code values → target choice (native VR vs `EBSF_fAndroidAuto__notifyKeyEvent` vs other apps) — routing structure proven by strings 2026-12-30, the numeric map un-extracted.

## Evidence log (dated, append-only)

- 2026-12-28 — first report (agent A, W5). pefile census: exe 2,783 imp/14 DLLs (NDeviceLib 1,633, IPILib 745), 74 template exports; adapter 220 imp/6 DLLs, 20 exports (full list in §Interface). OpenSSL + COREDLL ordinal imports resolved against the unit's own `libeay32/ssleay32` (re-carved from `DSK0.img` via `w7_install/carve_apl.py`; 1,232,896/275,968 B — present at APL root, previously un-carved) and ROM `coredll.dll` (2,193 named exports) — `TLSv1_2_client_method`/`X509_verify_cert`/memory-BIO client auth model; MFi ATC register strings; AOAP driver (`aoap.dll` AOAP-01.02.13) IOCTL/event surface; `AOA1:` handle. Startup.exe launch strings; `NATIVE_MANIFEST.ini` identity (ID 38/fn 96); initDB.dat FDB catalog entries; user.hv/default.hv GUID walk `SourceFilter\AndroidAuto → C3521B89… → DefaultAAP H264 Source → AAPSourceFilter.dll` (vs CarPlay `→ C524D951… → Symbio H264 Source`). Protobuf schema dump (~150 message/service names). IDA (adapter .i64 saved): `169.254.123.15` → `ReportDataForUDP` UDP :4000/4001 send path. All cited strings byte-counted in-file (ASCII+UTF-16LE); credential blob offsets noted, contents not extracted. Provenance correction: `AndroidAuto.exe` is **APL-only** (absent from RAMIMAGE/SWDL module banks — earlier tasking note wrong).

- 2026-12-30 — §voice-key section: chain proven from strings — NEventWatcher `NRmtCtlDeviceSubCpu` (handler 8) → HMIManager sole router (`OnRmtCtlEvent code[%04X]`; IPI republish `IPI_HMINotifyRmtCtlEvent::Set(int)`) → `EBSF_fAndroidAuto__notifyKeyEvent` while AA selected (availability/auth gated) → exe `UI_AndroidAutoService::notifyKeyEvent` → `NotifyKeyEvent::DoAction` → `AndroidAutoAppEventHandler::OnNotifyKeyEvent` → `AndroidAutoAppUserInput` `[Reciver][reportKey]` → `AndroidAutoAppController` → AAP `KeyEvent{key,isDown,timeStamp}`; binding set incl. `SEARCH` = Assistant trigger; `VoiceSessionNotification` return trip (SPEECH resource, `NOTIFY_DIM_VOICE_RECOGNITION_INFO_UPDATE_EVENT`, `getVoiceRecognitionStatus` query). OEM spellings (`Recongnition`, `[Reciver]`) kept verbatim from the binaries.
