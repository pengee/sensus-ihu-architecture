# IPI event catalog

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/ipicatalog.py <path-to-IPILib.dll>` (`generated 2026-12-29T00:45:52Z`).

Evidence base: RAMIMAGE/modules/IPILib.dll (IHU 3.2), static export analysis — see [Methodology](../methodology.md).

`IPILib.dll` is the IHU's inter-process event bus: every app talks over **IPI events**. This catalog reconstructs the bus surface from the module's export table — MSVC-mangled C++ names rendered as `Class::Method`; no disassembly is involved.

**How to read it** (from the mangling): *sender (static) functions* (`Class@@SA…`) are the "post this event" APIs, e.g. `IPI_Navi::NotifyLowFuel`; `OnIPI_…` virtuals are the handler slots declared on `*EventReceiver` classes; ctor/dtor/vftable exports (`??…`) are counted per class but not listed by name. Domains follow the module's own app registry (`IPI_APLNAME_*` data exports — 40 names), plus `DATASERVER`, `VOICE_VR` and a `CORE` catch-all for bus plumbing and unscoped events.

Parse stats: `IPILib.dll` export slots — `8192` named (all parsed), `1662` ordinal-only, mapped to `1028` classes.

## Summary

| Domain | Classes | Event classes | Sender (static) fns | Receiver classes |
|---|---:|---:|---:|---:|
| [ADB](#adb) | 43 | 34 | 27 | 2 |
| [AMM](#amm) | 11 | 6 | 2 | 2 |
| [ANDROIDAUTO](#androidauto) | 15 | 10 | 6 | 2 |
| [AV](#av) | 13 | 7 | 4 | 2 |
| [BROWSER](#browser) | 18 | 12 | 3 | 2 |
| [BT](#bt) | 54 | 41 | 23 | 2 |
| [CAMERA](#camera) | 9 | 4 | 1 | 2 |
| [COM](#com) | 69 | 54 | 0 | 0 |
| [COMMUNICATION](#communication) | 15 | 5 | 45 | 4 |
| [DATASERVER](#dataserver) | 23 | 18 | 6 | 2 |
| [DFT](#dft) | 11 | 6 | 4 | 2 |
| [DIAG](#diag) | 53 | 48 | 16 | 2 |
| [DIM](#dim) | 10 | 5 | 2 | 2 |
| [DIPO](#dipo) | 11 | 6 | 3 | 2 |
| [DLNA](#dlna) | 11 | 6 | 2 | 2 |
| [DOCVIEW](#docview) | 9 | 4 | 2 | 2 |
| [DTV](#dtv) | 8 | 3 | 1 | 2 |
| [FILE_CLEANER](#file_cleaner) | 9 | 4 | 2 | 2 |
| [FIM](#fim) | 15 | 10 | 2 | 2 |
| [HMI](#hmi) | 122 | 108 | 54 | 2 |
| [ICD](#icd) | 9 | 4 | 1 | 2 |
| [MAPUPDATE](#mapupdate) | 31 | 25 | 20 | 2 |
| [MIRRORLINK](#mirrorlink) | 24 | 19 | 12 | 2 |
| [MISC](#misc) | 13 | 8 | 4 | 2 |
| [MSG](#msg) | 21 | 16 | 8 | 2 |
| [NAVI](#navi) | 81 | 67 | 29 | 2 |
| [OTA](#ota) | 20 | 15 | 7 | 2 |
| [PLAYER](#player) | 13 | 8 | 1 | 2 |
| [QTARBITER](#qtarbiter) | 28 | 23 | 17 | 2 |
| [RADIO](#radio) | 17 | 11 | 2 | 2 |
| [RESOURCE](#resource) | 15 | 10 | 2 | 2 |
| [TEL](#tel) | 36 | 28 | 16 | 2 |
| [TELEMATICS](#telematics) | 37 | 32 | 2 | 2 |
| [TOM](#tom) | 10 | 5 | 1 | 2 |
| [UGW](#ugw) | 8 | 3 | 0 | 2 |
| [VF](#vf) | 21 | 8 | 2 | 2 |
| [VOICE_VR](#voice_vr) | 19 | 7 | 0 | 0 |
| [WLAN](#wlan) | 8 | 3 | 0 | 2 |
| [CORE](#core) | 88 | 59 | 38 | 2 |
| **Total** | **1028** | **742** | **367** | **76** |

## Domains

### ADB

43 classes · 34 event classes · 27 sender fns · 1 static accessor · 2 receiver classes · 127 virtual methods · 241 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_ADB::ADBInvalidStatusReply`, `IPI_ADB::DataChangedStatus`, `IPI_ADB::DownloadCompStatus`, `IPI_ADB::DownloadUnCompStatus`, `IPI_ADB::GetDownloadModeList`, `IPI_ADBExtIF::ADBReplyNREvent`, `IPI_ADBExtIF::ADBReplyStringSearchEvent`, `IPI_ADBExtIF::NotifyADBCreateBegin`, `IPI_ADBExtIF::NotifyADBDataChanged`, `IPI_ADBExtIF::NotifyADBInvalidStatus`, `IPI_ADBExtIF::NotifyDataChanged`, `IPI_ADBExtIF::NotifyDataReady`, `IPI_ADBExtIF::NotifyDownloadComp`, `IPI_ADBExtIF::NotifyDownloadCompForTEL`, `IPI_ADBExtIF::NotifyGetEntryInfoEvent`, `IPI_ADBExtIF::NotifyPBAPConnectForRetry`, `IPI_ADBExtIF::NotifyReplyConfirmDisconnectProfileEvent`, `IPI_ADBExtIF::NotifyReplyGetDownloadListEvent`, `IPI_ADBExtIF::NotifyReplySetDownloadListEvent`, `IPI_ADBExtIF::NotifyRequestEntryInfoEvent`, `IPI_ADBExtIF::NotifyRequestEntryNoEvent`, `IPI_ADBExtIF::NotifySCallEntryEvent`, `IPI_ADBExtIF::NotifySCallEntry_ECallEvent`, `IPI_ADBExtIF::NotifySaveNavigationContainerFinEvent`, `IPI_ADBExtIF::NotifySpeechDBDelete`, `IPI_ADBExtIF::NotifySpeechDataUpdate`, `IPI_ADBExtIF::NotifyVCardStopEvent`

**Receiver classes:** `IPI_ADBReplyEventReceiver`, `IPI_ADBRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_ADBReplyEventReceiver` (22): `OnADBReplyNREvent`, `OnADBReplySCallEntryEvent`, `OnADBReplySCallEntry_ECallEvent`, `OnADBReplyvCardStopEvent`, `OnIPI_ADBCreateBeginEvent`, `OnIPI_ADBInvalidStatusEvent`, `OnIPI_ADBReplyConfirmDisconnectProfileEvent`, `OnIPI_ADBReplyEntryInfoEvent`, `OnIPI_ADBReplyEntryNoEvent`, `OnIPI_ADBReplyGetDLModeListEvent`, `OnIPI_ADBReplySetDLModeListEvent`, `OnIPI_ADBReplyStringSearchEvent`, `OnIPI_ADBResponseGetEntryEvent`, `OnIPI_ADBSaveNaviContainerFinEvent`, `OnIPI_ADB_DataChangedStatusEvent`, `OnIPI_ADB_TELDownloadCompStatusEvent`, `OnIPI_ADB_TELNotifyPBAPConnectEvent`, `OnIPI_DataChangedStatusEvent`, `OnIPI_DataReadyStatusEvent`, `OnIPI_DownloadCompStatusEvent`, `OnIPI_SpeechDBDeleteEvent`, `OnIPI_SpeechDataUpdateEvent`
    - `IPI_ADBRequestEventReceiver` (3): `OnIPI_ADBGetDownloadModeListEvent`, `OnIPI_ADBRequestConfirmDisconnectProfileEvent`, `OnIPI_ADBSetDownloadModeListEvent`

**Reply event classes (12):** `IPI_ADBInvalidStatusReplyEvent`, `IPI_ADBReplyConfirmDisconnectProfileEvent`, `IPI_ADBReplyEntryInfoEvent`, `IPI_ADBReplyEntryNoEvent`, `IPI_ADBReplyEvent`, `IPI_ADBReplyGetDLModeListEvent`, `IPI_ADBReplyNREvent`, `IPI_ADBReplySCallEntryEvent`, `IPI_ADBReplySCallEntry_ECallEvent`, `IPI_ADBReplySetDownloadModeListEvent`, `IPI_ADBReplyStringSearchEvent`, `IPI_ADBReplyVCardStopEvent`

**Notify event classes (1):** `IPI_ADB_TELNotifyPBAPConnectEvent`

???+ info "All 43 classes in ADB"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_ADB` | service/IF | 9 | 5 | 0 | 3 |
    | `IPI_ADB_DataChangedStatusEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADB_EntryInfo` | support | 7 | 0 | 2 | 5 |
    | `IPI_ADB_RequestAddressBookImportCancelEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADB_RequestAddressBookImportEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADB_TELDownloadCompStatusEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADB_TELNotifyPBAPConnectEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBCreateBeginEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBDownloadModeInfo` | support | 9 | 0 | 2 | 5 |
    | `IPI_ADBDownloadModeInfoObjList` | support | 13 | 0 | 0 | 5 |
    | `IPI_ADBDownloadModeInfoObjListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_ADBExtIF` | service/IF | 27 | 22 | 0 | 5 |
    | `IPI_ADBExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_ADBGetDownloadModeListEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADBInvalidStatusEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_ADBInvalidStatusReplyEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBReplyConfirmDisconnectProfileEvent` | event | 8 | 0 | 3 | 4 |
    | `IPI_ADBReplyEntryInfoEvent` | event | 12 | 0 | 3 | 6 |
    | `IPI_ADBReplyEntryNoEvent` | event | 12 | 0 | 3 | 6 |
    | `IPI_ADBReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_ADBReplyEventReceiver` | receiver | 27 | 0 | 22 | 5 |
    | `IPI_ADBReplyGetDLModeListEvent` | event | 13 | 0 | 3 | 6 |
    | `IPI_ADBReplyNREvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBReplySCallEntry_ECallEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBReplySCallEntryEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBReplySetDownloadModeListEvent` | event | 8 | 0 | 3 | 4 |
    | `IPI_ADBReplyStringSearchEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADBReplyVCardStopEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBRequestConfirmDisconnectProfileEvent` | event | 7 | 0 | 3 | 4 |
    | `IPI_ADBRequestEntryInfoEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_ADBRequestEntryNoEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_ADBRequestEventReceiver` | receiver | 8 | 0 | 3 | 5 |
    | `IPI_ADBRequestGetEntryEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_ADBRequestNREvent` | event | 8 | 0 | 3 | 4 |
    | `IPI_ADBRequestSaveNaviContainerEvent` | event | 13 | 0 | 3 | 6 |
    | `IPI_ADBRequestSCallEntry_ECallEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADBRequestSCallEntryEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADBRequestStringSearchEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADBRequestvCardEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ADBResponseGetEntryEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_ADBSaveNaviContainerFinEvent` | event | 13 | 0 | 3 | 6 |
    | `IPI_ADBSetDownloadModeListEvent` | event | 12 | 0 | 3 | 6 |

### AMM

11 classes · 6 event classes · 2 sender fns · 0 static accessors · 2 receiver classes · 14 virtual methods · 59 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_AMM::ChangeAudioSource`, `IPI_AMM::NotifyStartEndAudioSource`

**Receiver classes:** `IPI_AMMReplyEventReceiver`, `IPI_AMMRequestEventReceiver`

**Reply event classes (1):** `IPI_AMMReplyEvent`

**Notify event classes (1):** `IPI_AMMNotifyStartEndAudioSourceEvent`

???+ info "All 11 classes in AMM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_AMM` | service/IF | 6 | 2 | 0 | 3 |
    | `IPI_AMMChangeAudioSourceEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_AMMExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_AMMExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_AMMNotifyStartEndAudioSourceEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_AMMReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_AMMReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AMMRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_AMMRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AMMRequestInfoSourceChangeEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_AMMRequestTACancelEvent` | event | 9 | 0 | 3 | 6 |

### ANDROIDAUTO

15 classes · 10 event classes · 6 sender fns · 1 static accessor · 2 receiver classes · 26 virtual methods · 81 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_AndroidAuto::InformationSourceChange`, `IPI_AndroidAuto::NotifyBTAuthData`, `IPI_AndroidAuto::NotifyBTPairingComp`, `IPI_AndroidAuto::NotifyBluetoothPairingReady`, `IPI_AndroidAuto::NotifyConnectUnknownDevice`, `IPI_AndroidAuto::NotifyTouchEvent`

**Receiver classes:** `IPI_AndroidAutoReplyEventReceiver`, `IPI_AndroidAutoRequestEventReceiver`

**Reply event classes (1):** `IPI_AndroidAutoReplyEvent`

**Notify event classes (5):** `IPI_AndroidAutoNotifyBTAuthDataEvent`, `IPI_AndroidAutoNotifyBTPairingCompEvent`, `IPI_AndroidAutoNotifyBluetoothPairingReadyEvent`, `IPI_AndroidAutoNotifyConnectUnknownDeviceEvent`, `IPI_AndroidAutoNotifyTouchEvent`

???+ info "All 15 classes in ANDROIDAUTO"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_AndroidAuto` | service/IF | 10 | 6 | 0 | 3 |
    | `IPI_AndroidAutoExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_AndroidAutoExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_AndroidAutoInformationSourceChangeEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_AndroidAutoNotifyBluetoothPairingReadyEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_AndroidAutoNotifyBTAuthDataEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_AndroidAutoNotifyBTPairingCompEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_AndroidAutoNotifyConnectUnknownDeviceEvent` | event | 12 | 0 | 3 | 6 |
    | `IPI_AndroidAutoNotifyTouchEvent` | event | 10 | 0 | 3 | 4 |
    | `IPI_AndroidAutoReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_AndroidAutoReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AndroidAutoRequestDiagCommandToAndroidAutoEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_AndroidAutoRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_AndroidAutoRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AndroidAutoRequestStartAndroidAutoAuthenticationEvent` | event | 10 | 0 | 3 | 6 |

### AV

13 classes · 7 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 19 virtual methods · 70 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_AV::NotifyStationInfo`, `IPI_AVExtIF::NotifyAudioSourceStatus`, `IPI_AVExtIF::NotifyStopStreaming`, `IPI_AVExtIF::NotifyStreamingStatus`

**Receiver classes:** `IPI_AVReplyEventReceiver`, `IPI_AVRequestEventReceiver`

**Reply event classes (1):** `IPI_AVReplyEvent`

???+ info "All 13 classes in AV"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_AV` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_AVAudioSourceStatusEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_AVExtIF` | service/IF | 8 | 3 | 0 | 5 |
    | `IPI_AVExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_AVReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_AVReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AVRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_AVRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AVRequestStopStreamingEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_AVResponseStopStreamingEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_AVStationInfo` | support | 11 | 0 | 2 | 5 |
    | `IPI_AVStationInfoEvent` | event | 14 | 0 | 3 | 6 |
    | `IPI_AVStreamingStatusEvent` | event | 11 | 0 | 3 | 6 |

### BROWSER

18 classes · 12 event classes · 3 sender fns · 1 static accessor · 2 receiver classes · 24 virtual methods · 95 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Browser::AbortProcessingOnlineUserData`, `IPI_Browser::NotifyBrowsingEndPermission`, `IPI_Browser::NotifyFinishingImportOnlineUserData`

**Receiver classes:** `IPI_BrowserReplyEventReceiver`, `IPI_BrowserRequestEventReceiver`

**Reply event classes (5):** `IPI_BrowserExchangeDataReplyEvent`, `IPI_BrowserReplyCheckedPhoneNumberEvent`, `IPI_BrowserReplyDiagOwnersManualPartNumberEvent`, `IPI_BrowserReplyEvent`, `IPI_BrowserReplyImportedAddressBookEvent`

**Notify event classes (2):** `IPI_BrowserNotifyBrowsingEndPermissionEvent`, `IPI_BrowserNotifyFinishingImportEvent`

???+ info "All 18 classes in BROWSER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Browser` | service/IF | 7 | 3 | 0 | 3 |
    | `IPI_BrowserAbortProcessingOUDEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_BrowserExchangeDataEvent` | event | 14 | 0 | 2 | 6 |
    | `IPI_BrowserExchangeDataReplyEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_BrowserExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_BrowserExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_BrowserNotifyBrowsingEndPermissionEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_BrowserNotifyFinishingImportEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_BrowserReplyCheckedPhoneNumberEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BrowserReplyDiagOwnersManualPartNumberEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_BrowserReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_BrowserReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_BrowserReplyImportedAddressBookEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_BrowserRequestDiagCommandToBrowserEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_BrowserRequestEndBlockOwnersManualEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_BrowserRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_BrowserRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_BrowserRequestStartBlockOwnersManualEnvet` | support | 8 | 0 | 2 | 6 |

### BT

54 classes · 41 event classes · 23 sender fns · 1 static accessor · 2 receiver classes · 116 virtual methods · 294 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_BT::NotifyAAPStatus`, `IPI_BTExtIF::NotifyConnectDeviceStatus`, `IPI_BTExtIF::NotifyDataCommInfo`, `IPI_BTExtIF::NotifyDeviceListStatus`, `IPI_BTExtIF::NotifyDisconnectInvalidAVP`, `IPI_BTExtIF::NotifyLastAudioDeviceInfo`, `IPI_BTExtIF::NotifyMAPMASStatus`, `IPI_BTExtIF::NotifyOPPConnectStatus`, `IPI_BTExtIF::NotifyProhibitMAPMASConnect`, `IPI_BTExtIF::NotifyResponseAvoidInterference`, `IPI_BTExtIF::NotifyResponseDataProfileConnect`, `IPI_BTExtIF::NotifyResponseDataProfileDisconnect`, `IPI_BTExtIF::NotifyResponseDeleteCallList`, `IPI_BTExtIF::NotifyResponseGetBluetoothInfo`, `IPI_BTExtIF::NotifyResponseGetMAPMASStatus`, `IPI_BTExtIF::NotifyResponseMAPMASConnect`, `IPI_BTExtIF::NotifyResponseMAPMASDisconnect`, `IPI_BTExtIF::NotifyResponseOPPConnect`, `IPI_BTExtIF::NotifyResponsePBAPConnect`, `IPI_BTExtIF::NotifyResponsePBAPDisconnect`, `IPI_BTExtIF::NotifyResponsePluggingDeviceAVPDisonnect`, `IPI_BTExtIF::NotifyResponseTalkingModeChange`, `IPI_BTExtIF::NotifySCOConnectStatus`

**Receiver classes:** `IPI_BTReplyEventReceiver`, `IPI_BTRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_BTReplyEventReceiver` (8): `OnIPI_BTDisconnectInvalidAVPEvent`, `OnIPI_BTLastAudioDeviceInfoEvent`, `OnIPI_BTResponseAvoidInterferenceEvent`, `OnIPI_BTResponseMAPMASDisconnectEvent`, `OnIPI_BTResponsePBAPConnectEvent`, `OnIPI_BTResponsePBAPDisconnectEvent`, `OnIPI_BTResponsePluggingDeviceAVPDisonnectEvent`, `OnIPI_BTResponseTalkingModeChangeEvent`
    - `IPI_BTRequestEventReceiver` (8): `OnIPI_BTAAPStatusNotificationEvent`, `OnIPI_BTRequestAvoidInterferenceEvent`, `OnIPI_BTRequestBlutoothPairingEvent`, `OnIPI_BTRequestMAPMASDisconnectEvent`, `OnIPI_BTRequestPBAPConnectEvent`, `OnIPI_BTRequestPBAPDisconnectEvent`, `OnIPI_BTRequestPluggingDeviceAVPDisonnectEvent`, `OnIPI_BTRequestTalkingModeChangeEvent`

**Reply event classes (1):** `IPI_BTReplyEvent`

???+ info "All 54 classes in BT"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_BT` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_BTAAPStatusNotificationEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_BTAuthDevInfo` | support | 12 | 0 | 2 | 5 |
    | `IPI_BTAuthDevInfoObjList` | support | 13 | 0 | 0 | 5 |
    | `IPI_BTAuthDevInfoObjListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_BTChannelInfo` | support | 1 | 0 | 0 | 1 |
    | `IPI_BTConnectDeviceInfo` | support | 27 | 0 | 2 | 5 |
    | `IPI_BTConnectDeviceStatusEvent` | event | 28 | 0 | 3 | 6 |
    | `IPI_BTDataCommInfoEvent` | event | 14 | 0 | 3 | 6 |
    | `IPI_BTDeviceListStatusEvent` | event | 15 | 0 | 3 | 6 |
    | `IPI_BTDisconnectInvalidAVPEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_BTExtIF` | service/IF | 25 | 22 | 0 | 3 |
    | `IPI_BTExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_BTLastAudioDeviceInfoEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_BTMAPMASDevInfo` | support | 1 | 0 | 0 | 1 |
    | `IPI_BTMAPMASInfo` | support | 4 | 0 | 0 | 4 |
    | `IPI_BTMAPMASStatusEvent` | event | 16 | 0 | 3 | 6 |
    | `IPI_BTOPPConnectStatusEvent` | event | 13 | 0 | 3 | 6 |
    | `IPI_BTProfileInfo` | support | 1 | 0 | 0 | 1 |
    | `IPI_BTProhibitMAPMASConnectEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_BTReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_BTReplyEventReceiver` | receiver | 13 | 0 | 8 | 5 |
    | `IPI_BTRequestAvoidInterferenceEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_BTRequestBluetoothPairingEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_BTRequestCancelDataProfileConnectEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_BTRequestDataProfileConnectEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_BTRequestDataProfileDisconnectEvent` | event | 10 | 0 | 3 | 6 |
    | `IPI_BTRequestDeleteCallListEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_BTRequestDiagCommandToBTEvent` | event | 11 | 0 | 3 | 6 |
    | `IPI_BTRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_BTRequestEventReceiver` | receiver | 13 | 0 | 8 | 5 |
    | `IPI_BTRequestGetBluetoothInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_BTRequestGetMAPMASStatusEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTRequestMAPMASConnectEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_BTRequestMAPMASDisconnectEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_BTRequestOPPConnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTRequestPBAPConnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTRequestPBAPDisconnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTRequestPluggingDeviceAVPDisonnectEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_BTRequestTalkingModeChangeEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_BTResponseAvoidInterferenceEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponseDataProfileConnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponseDataProfileDisconnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponseDeleteCallListEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponseGetBluetoothInfoEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_BTResponseGetMAPMASStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_BTResponseMAPMASConnectEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_BTResponseMAPMASDisconnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponseOPPConnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponsePBAPConnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponsePBAPDisconnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponsePluggingDeviceAVPDisonnectEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTResponseTalkingModeChangeEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_BTSCOConnectStatusEvent` | event | 14 | 0 | 2 | 6 |

### CAMERA

9 classes · 4 event classes · 1 sender fn · 1 static accessor · 2 receiver classes · 6 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_CameraExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_CameraReplyEventReceiver`, `IPI_CameraRequestEventReceiver`

**Reply event classes (1):** `IPI_CameraReplyEvent`

???+ info "All 9 classes in CAMERA"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Camera` | service/IF | 4 | 0 | 0 | 3 |
    | `IPI_CameraExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_CameraExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_CameraReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_CameraReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_CameraRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_CameraRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_CameraRequestYYYYEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_CameraXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### COM

69 classes · 54 event classes · 0 sender fns · 0 static accessors · 0 receiver classes · 123 virtual methods · 288 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

???+ info "All 69 classes in COM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_COM_ADP_STAT` | support | 1 | 0 | 0 | 1 |
    | `IPI_COMAddRoutingEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMChangeIapInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMChangeIapPrioritiesEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMChangeSelectIapEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMConnectInternetEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMConnectInternetPreCheckedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMConnectionInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMConnectionInfoGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMDataCommStoppedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMDataCommunicationInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMDataDeviceInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMDeleteRoutingEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMDisconnectInternetEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetConnectionInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetGpcsCountryListEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetGpcsProviderInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetGpcsProviderListEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetGpcsProviderSubsetListEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetIapInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetIapListEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetRemoteDevAdpNameEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGetSelectIapEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGpcsCountry` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMGpcsCountryList` | support | 9 | 0 | 1 | 5 |
    | `IPI_COMGpcsCountryListGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGpcsProvider` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMGpcsProviderInfoGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGpcsProviderList` | support | 9 | 0 | 1 | 5 |
    | `IPI_COMGpcsProviderListGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMGpcsProviderSubset` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMGpcsProviderSubsetList` | support | 9 | 0 | 1 | 5 |
    | `IPI_COMGpcsProviderSubsetListGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMIap` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMIapInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMIapInfoChangedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMIapInfoGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMIapList` | support | 9 | 0 | 1 | 5 |
    | `IPI_COMIapListGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMIapPrioritiesChangedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMInternetConnectedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMInternetConnectStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMInternetDisconnectedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMInternetServiceStartedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMInternetServiceStoppedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMIPNetworkStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMIPNetworkStatusInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_CommandResultEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_COMPreCheckConnectInternetEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMProviderInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMRemoteDevAdpNameGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMRequestDiagCommandToCommEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMRequestNetworkStatusToCommEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMRoutingAddedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMRoutingDeletedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMRoutingInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_COMSelectIapChangedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMSelectIapGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMServiceSetUpEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMSetupEventService` | support | 6 | 0 | 2 | 4 |
    | `IPI_COMStartInternetServiceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMStartupFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMStopDataCommEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMStopInternetServiceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMSubscribeDataCommunicationInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMUnsubscribeDataCommunicationInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMUpdateCertificateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMUpdateIapEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_COMUpdateSelectIapEvent` | event | 6 | 0 | 2 | 4 |

### COMMUNICATION

15 classes · 5 event classes · 45 sender fns · 2 static accessors · 4 receiver classes · 17 virtual methods · 64 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_CommunicationExtIF::NotifyETCGuidanceSetting`, `IPI_Communicator::AddRouting`, `IPI_Communicator::ChangeIapInfo`, `IPI_Communicator::ChangeSelectIap`, `IPI_Communicator::ConnectInternet`, `IPI_Communicator::DeleteRouting`, `IPI_Communicator::DisconnectInternet`, `IPI_Communicator::GetConnectionInfo`, `IPI_Communicator::GetGpcsCountryList`, `IPI_Communicator::GetGpcsProviderInfo`, `IPI_Communicator::GetGpcsProviderList`, `IPI_Communicator::GetGpcsProviderSubsetList`, `IPI_Communicator::GetIapInfo`, `IPI_Communicator::GetIapList`, `IPI_Communicator::GetRemoteDevAdpName`, `IPI_Communicator::GetSelectIap`, `IPI_CommunicatorExtIF::NotifyConnectInternetPreChecked`, `IPI_CommunicatorExtIF::NotifyConnectionInfoGot`, `IPI_CommunicatorExtIF::NotifyDataCommStopped`, `IPI_CommunicatorExtIF::NotifyDataCommunicationInfo`, `IPI_CommunicatorExtIF::NotifyDataDeviceInfo`, `IPI_CommunicatorExtIF::NotifyGpcsCountryListGot`, `IPI_CommunicatorExtIF::NotifyGpcsProviderInfoGot`, `IPI_CommunicatorExtIF::NotifyGpcsProviderListGot`, `IPI_CommunicatorExtIF::NotifyGpcsProviderSubsetListGot`, `IPI_CommunicatorExtIF::NotifyIPNetworkStatus`, `IPI_CommunicatorExtIF::NotifyIapInfoChanged`, `IPI_CommunicatorExtIF::NotifyIapInfoGot`, `IPI_CommunicatorExtIF::NotifyIapListGot`, `IPI_CommunicatorExtIF::NotifyIapPrioritiesChanged`, `IPI_CommunicatorExtIF::NotifyInternetConnectStatus`, `IPI_CommunicatorExtIF::NotifyInternetConnected`, `IPI_CommunicatorExtIF::NotifyInternetDisconnected`, `IPI_CommunicatorExtIF::NotifyInternetServiceStarted`, `IPI_CommunicatorExtIF::NotifyInternetServiceStopped`, `IPI_CommunicatorExtIF::NotifyRemoteDevAdpNameGot`, `IPI_CommunicatorExtIF::NotifyRoutingAdded`, `IPI_CommunicatorExtIF::NotifyRoutingDeleted`, `IPI_CommunicatorExtIF::NotifySelectIapChanged`, `IPI_CommunicatorExtIF::NotifySelectIapGot`, `IPI_CommunicatorExtIF::NotifyServiceSetup`, `IPI_CommunicatorExtIF::NotifyStartupFin`, `IPI_CommunicatorExtIF::NotifyUpdateCertificate`, `IPI_CommunicatorExtIF::NotifyUpdateIap`, `IPI_CommunicatorExtIF::NotifyUpdateSelectIap`

**Receiver classes:** `IPI_CommunicationReplyEventReceiver`, `IPI_CommunicationRequestEventReceiver`, `IPI_CommunicatorReplyEventReceiver`, `IPI_CommunicatorRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_CommunicatorReplyEventReceiver` (5): `OnIPI_COMIPNetworkStatusEvent`, `OnIPI_COMInternetServiceStartedEvent`, `OnIPI_COMInternetServiceStoppedEvent`, `OnIPI_COMRemoteDevAdpNameGotEvent`, `OnIPI_COMServiceSetUpEvent`
    - `IPI_CommunicatorRequestEventReceiver` (5): `OnIPI_COMGetRemoteDevAdpNameEvent`, `OnIPI_COMRequestNetworkStatusToCommEvent`, `OnIPI_COMSetUpServiceEvent`, `OnIPI_COMStartInternetServiceEvent`, `OnIPI_COMStopInternetServiceEvent`

**Reply event classes (2):** `IPI_CommunicationReplyEvent`, `IPI_CommunicatorReplyEvent`

**Notify event classes (1):** `IPI_CommunicationNotifyETCGuidanceSettingEvent`

???+ info "All 15 classes in COMMUNICATION"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Communication` | service/IF | 4 | 0 | 0 | 3 |
    | `IPI_CommunicationExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_CommunicationExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_CommunicationNotifyETCGuidanceSettingEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_CommunicationReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_CommunicationReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_CommunicationRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_CommunicationRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_Communicator` | service/IF | 19 | 15 | 0 | 3 |
    | `IPI_CommunicatorExtIF` | service/IF | 32 | 29 | 0 | 3 |
    | `IPI_CommunicatorExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_CommunicatorReplyEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_CommunicatorReplyEventReceiver` | receiver | 8 | 0 | 5 | 3 |
    | `IPI_CommunicatorRequestEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_CommunicatorRequestEventReceiver` | receiver | 8 | 0 | 5 | 3 |

### DATASERVER

23 classes · 18 event classes · 6 sender fns · 1 static accessor · 2 receiver classes · 33 virtual methods · 128 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DataServer::FinExDeviceDataResetEvent`, `IPI_DataServer::NotifyImportExportExecDeter`, `IPI_DataServer::NotifyImportExportStart`, `IPI_DataServer::NotifyNaviCommand`, `IPI_DataServer::NotifyOnlineUserDataImport`, `IPI_DataServer::NotifyReadyImport`

**Receiver classes:** `IPI_DataServerReplyEventReceiver`, `IPI_DataServerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_DataServerReplyEventReceiver` (2): `OnIPI_DataServerReplyInstallPermissionMapUpdateEvent`, `OnIPI_DataServerReplyInstallPermissionOTAManagerEvent`

**Reply event classes (3):** `IPI_DataServerReplyEvent`, `IPI_DataServerReplyInstallPermissionMapUpdateEvent`, `IPI_DataServerReplyInstallPermissionOTAManagerEvent`

**Notify event classes (2):** `IPI_DataServerNotifyNaviCommandEvent`, `IPI_DataServerNotifyReadyImportEvent`

???+ info "All 23 classes in DATASERVER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DataChangedStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DataReadyStatusEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_DataServer` | service/IF | 10 | 6 | 0 | 3 |
    | `IPI_DataServerConfirmDeviceDataEvent` | event | 9 | 0 | 2 | 7 |
    | `IPI_DataServerExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_DataServerExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DataServerFinExDeviceDataResetEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DataServerImportExportExecDeterEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DataServerImportExportStartEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DataServerNaviCommandEvent` | event | 8 | 0 | 1 | 7 |
    | `IPI_DataServerNaviCommandResultEvent` | event | 9 | 0 | 2 | 7 |
    | `IPI_DataServerNotifyNaviCommandEvent` | event | 8 | 0 | 1 | 7 |
    | `IPI_DataServerNotifyReadyImportEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DataServerOnlineUserDataImportEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DataServerReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DataServerReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_DataServerReplyInstallPermissionMapUpdateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DataServerReplyInstallPermissionOTAManagerEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DataServerRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DataServerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DataServerRequestInstallPermissionMapUpdateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DataServerRequestInstallPermissionOTAManagerEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DataServerSendNaviCommandEvent` | event | 8 | 0 | 1 | 7 |

### DFT

11 classes · 6 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 10 virtual methods · 59 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DfT::NotifyDiagOperateEvent`, `IPI_DfT::NotifyRotaryInfoEvent`, `IPI_DfT::NotifyUGWOperateEvent`, `IPI_DfTExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_DfTReplyEventReceiver`, `IPI_DfTRequestEventReceiver`

**Reply event classes (1):** `IPI_DfTReplyEvent`

**Notify event classes (3):** `IPI_DfTNotifyDiagOperateEvent`, `IPI_DfTNotifyRotaryInfoEvent`, `IPI_DfTNotifyUGWOperateEvent`

???+ info "All 11 classes in DFT"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DfT` | service/IF | 7 | 3 | 0 | 3 |
    | `IPI_DfTExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_DfTExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DfTNotifyDiagOperateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DfTNotifyRotaryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DfTNotifyUGWOperateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DfTReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DfTReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DfTRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DfTRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DfTXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### DIAG

53 classes · 48 event classes · 16 sender fns · 1 static accessor · 2 receiver classes · 107 virtual methods · 207 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Diag::DtcClear`, `IPI_Diag::FinChangeCIEvent`, `IPI_Diag::FinChangeSystemParameterEvent`, `IPI_Diag::FinChangeUserDataEvent`, `IPI_Diag::FinExDeviceDataResetEvent`, `IPI_Diag::GetDiagOwnersManualPartNumber`, `IPI_Diag::GetScreenShotLogFIM`, `IPI_Diag::GetSoftWareVersionFIM`, `IPI_Diag::InputSourceRes`, `IPI_Diag::NotifyInfoSourceChange`, `IPI_Diag::NotifyInstall`, `IPI_Diag::NotifyInstallCancel`, `IPI_Diag::NotifyLoadingMediaInfo`, `IPI_Diag::OutputSerialLogSetting`, `IPI_DiagExtIF::NotifyDiagXXXXUpdated`, `IPI_DiagExtIF::NotifyResponseUds`

**Receiver classes:** `IPI_DiagReplyEventReceiver`, `IPI_DiagRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_DiagReplyEventReceiver` (12): `OnIPI_DiagReplyChangeSideEvent`, `OnIPI_DiagReplyDiagCommandFromAndroidAutoEvent`, `OnIPI_DiagReplyDiagCommandFromDIMEvent`, `OnIPI_DiagReplyDiagCommandFromDiPOEvent`, `OnIPI_DiagReplyDiagCommandFromMsgEvent`, `OnIPI_DiagReplyDiagCommandFromWLANEvent`, `OnIPI_DiagReplyNetworkStatusFromCommEvent`, `OnIPI_DiagReplyStartSensorRecordEvent`, `OnIPI_DiagReplyStopSensorRecordEvent`, `OnIPI_DiagReplySwdlEndBlockOwnersManualEvent`, `OnIPI_DiagReplySwdlStartBlockOwnersManualEvent`, `OnIPI_DiagResponseUdsEvent`

**Reply event classes (24):** `IPI_DiagReplyChangeSideEvent`, `IPI_DiagReplyDiagCommandFromAndroidAutoEvent`, `IPI_DiagReplyDiagCommandFromBTEvent`, `IPI_DiagReplyDiagCommandFromBrowserEvent`, `IPI_DiagReplyDiagCommandFromCommEvent`, `IPI_DiagReplyDiagCommandFromDIMEvent`, `IPI_DiagReplyDiagCommandFromDLNAEvent`, `IPI_DiagReplyDiagCommandFromDiPOEvent`, `IPI_DiagReplyDiagCommandFromHmiEvent`, `IPI_DiagReplyDiagCommandFromMapUpdateEvent`, `IPI_DiagReplyDiagCommandFromMsgEvent`, `IPI_DiagReplyDiagCommandFromNaviEvent`, `IPI_DiagReplyDiagCommandFromPlayerEvent`, `IPI_DiagReplyDiagCommandFromTelEvent`, `IPI_DiagReplyDiagCommandFromTelematicsEvent`, `IPI_DiagReplyDiagCommandFromTunerEvent`, `IPI_DiagReplyDiagCommandFromVFuncEvent`, `IPI_DiagReplyDiagCommandFromWLANEvent`, `IPI_DiagReplyEvent`, `IPI_DiagReplyNetworkStatusFromCommEvent`, `IPI_DiagReplyStartSensorRecordEvent`, `IPI_DiagReplyStopSensorRecordEvent`, `IPI_DiagReplySwdlEndBlockOwnersManualEvent`, `IPI_DiagReplySwdlStartBlockOwnersManualEvent`

**Notify event classes (3):** `IPI_DiagNotifyInfoSourceChangeEvent`, `IPI_DiagNotifyInstallCancelEvent`, `IPI_DiagNotifyInstallEvent`

???+ info "All 53 classes in DIAG"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Diag` | service/IF | 18 | 14 | 0 | 3 |
    | `IPI_DiagDtcClearEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagExtIF` | service/IF | 5 | 2 | 0 | 3 |
    | `IPI_DiagExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_DiagFinChangeCIEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagFinChangeSystemParameterEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagFinChangeUserDataEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagFinExDeviceDataResetEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagGetDiagOwnersManualPartNumberEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagGetScreenShotLogEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagGetSoftWareVersionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagInputSourceResEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagLoadingMediaInfoEvent` | event | 10 | 0 | 2 | 4 |
    | `IPI_DiagNotifyInfoSourceChangeEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagNotifyInstallCancelEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagNotifyInstallEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagOutputSerialLogSettingEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagReplyChangeSideEvent` | event | 7 | 0 | 3 | 4 |
    | `IPI_DiagReplyDiagCommandFromAndroidAutoEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromBrowserEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromBTEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromCommEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromDIMEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromDiPOEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromDLNAEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromHmiEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromMapUpdateEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromMsgEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromNaviEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromPlayerEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromTelematicsEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromTelEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromTunerEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromVFuncEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyDiagCommandFromWLANEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagReplyEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_DiagReplyEventReceiver` | receiver | 15 | 0 | 12 | 3 |
    | `IPI_DiagReplyNetworkStatusFromCommEvent` | event | 11 | 0 | 2 | 4 |
    | `IPI_DiagReplyStartSensorRecordEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagReplyStopSensorRecordEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagReplySwdlEndBlockOwnersManualEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagReplySwdlStartBlockOwnersManualEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DiagRequestChangeSideEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagRequestEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_DiagRequestEventReceiver` | receiver | 3 | 0 | 0 | 3 |
    | `IPI_DiagResponseUdsEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagSerialLogCheckEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagServiceHistoryReadIHUEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagServiceHistoryWriteIHUEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagUdsEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DiagUsbCheckEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagWriteScreenShotLogEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_DiagXXXXUpdatedEvent` | event | 6 | 0 | 2 | 4 |

### DIM

10 classes · 5 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 8 virtual methods · 53 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DIM::OnIPI_EnableAPIX2LogChangedEvent`, `IPI_DIMExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_DIMReplyEventReceiver`, `IPI_DIMRequestEventReceiver`

**Reply event classes (1):** `IPI_DIMReplyEvent`

???+ info "All 10 classes in DIM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DIM` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_DIMExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_DIMExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DIMReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DIMReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DIMRequestDiagCommandToDIMEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_DIMRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DIMRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DIMRequestYYYYEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DIMXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### DIPO

11 classes · 6 event classes · 3 sender fns · 1 static accessor · 2 receiver classes · 10 virtual methods · 57 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DiPO::InformationSourceChange`, `IPI_DiPO::NotifyConnectCarPlayPreferredDevice`, `IPI_DiPO::NotifyTouchEvent`

**Receiver classes:** `IPI_DiPOReplyEventReceiver`, `IPI_DiPORequestEventReceiver`

**Reply event classes (1):** `IPI_DiPOReplyEvent`

**Notify event classes (2):** `IPI_DiPONotifyConnectCarPlayPreferredDeviceEvent`, `IPI_DiPONotifyTouchEvent`

???+ info "All 11 classes in DIPO"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DiPO` | service/IF | 7 | 3 | 0 | 3 |
    | `IPI_DiPOExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_DiPOExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DiPOInformationSourceChangeEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_DiPONotifyConnectCarPlayPreferredDeviceEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_DiPONotifyTouchEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_DiPOReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DiPOReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DiPORequestDiagCommandToDiPOEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_DiPORequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DiPORequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### DLNA

11 classes · 6 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 10 virtual methods · 55 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DLNA::NotifyIpaddrDisabled`, `IPI_DLNA::NotifyIpaddrEnabled`

**Receiver classes:** `IPI_DLNAReplyEventReceiver`, `IPI_DLNARequestEventReceiver`

**Reply event classes (1):** `IPI_DLNAReplyEvent`

**Notify event classes (2):** `IPI_DLNANotifyIpaddrDisabledEvent`, `IPI_DLNANotifyIpaddrEnabledEvent`

???+ info "All 11 classes in DLNA"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DLNA` | service/IF | 6 | 2 | 0 | 3 |
    | `IPI_DLNAExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_DLNAExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DLNANotifyIpaddrDisabledEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DLNANotifyIpaddrEnabledEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_DLNAReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DLNAReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DLNARequestDiagCommandToDLNAEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DLNARequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DLNARequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DLNARequestGetTpegUrlEvent` | event | 6 | 0 | 2 | 4 |

### DOCVIEW

9 classes · 4 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 7 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DocViewer::NotifyDownloadFin`, `IPI_DocViewerExtIF::DVNotifyDocViewInfo`

**Receiver classes:** `IPI_DocViewerReplyEventReceiver`, `IPI_DocViewerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_DocViewerReplyEventReceiver` (1): `OnIPI_DVNotifyDocViewInfo`

**Reply event classes (1):** `IPI_DocViewerReplyEvent`

**Notify event classes (2):** `IPI_DVNotifyDocViewInfoEvent`, `IPI_DVNotifyDownloadFinEvent`

???+ info "All 9 classes in DOCVIEW"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DocViewer` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_DocViewerExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_DocViewerExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DocViewerReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DocViewerReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_DocViewerRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DocViewerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DVNotifyDocViewInfoEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_DVNotifyDownloadFinEvent` | event | 9 | 0 | 2 | 6 |

### DTV

8 classes · 3 event classes · 1 sender fn · 1 static accessor · 2 receiver classes · 4 virtual methods · 39 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DTV::NotifyTPEGStatus`

**Receiver classes:** `IPI_DTVReplyEventReceiver`, `IPI_DTVRequestEventReceiver`

**Reply event classes (1):** `IPI_DTVReplyEvent`

**Notify event classes (1):** `IPI_DTVNotifyTPEGStatusEvent`

???+ info "All 8 classes in DTV"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DTV` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_DTVExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_DTVExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_DTVNotifyTPEGStatusEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_DTVReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DTVReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DTVRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_DTVRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### FILE_CLEANER

9 classes · 4 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 6 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_FileCleaner::NotifyFileCleanerRun`, `IPI_FileCleaner::NotifyFileCleanerStop`

**Receiver classes:** `IPI_FileCleanerReplyEventReceiver`, `IPI_FileCleanerRequestEventReceiver`

**Reply event classes (1):** `IPI_FileCleanerReplyEvent`

**Notify event classes (2):** `IPI_FileCleanerNotifyRunEvent`, `IPI_FileCleanerNotifyStopEvent`

???+ info "All 9 classes in FILE_CLEANER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_FileCleaner` | service/IF | 6 | 2 | 0 | 3 |
    | `IPI_FileCleanerExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_FileCleanerExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_FileCleanerNotifyRunEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_FileCleanerNotifyStopEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_FileCleanerReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_FileCleanerReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_FileCleanerRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_FileCleanerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### FIM

15 classes · 10 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 18 virtual methods · 55 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_FIM::NotifyInitializeBackup`, `IPI_FIM::NotifyInitializeBackup2`

**Receiver classes:** `IPI_FIMReplyEventReceiver`, `IPI_FIMRequestEventReceiver`

**Reply event classes (1):** `IPI_FIMReplyEvent`

**Notify event classes (2):** `IPI_FIMNotifyInitializeBackup2Event`, `IPI_FIMNotifyInitializeBackupEvent`

???+ info "All 15 classes in FIM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_FIM` | service/IF | 6 | 2 | 0 | 3 |
    | `IPI_FIMExtIF` | support | 3 | 0 | 0 | 3 |
    | `IPI_FIMExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_FIMNotifyInitializeBackup2Event` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMNotifyInitializeBackupEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMReplyEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_FIMReplyEventReceiver` | receiver | 3 | 0 | 0 | 3 |
    | `IPI_FIMRequestEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_FIMRequestEventReceiver` | receiver | 3 | 0 | 0 | 3 |
    | `IPI_FIMsetAllMapVersionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMsetFIMCameraChgResultEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMsetFIMCmdResultEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMsetHURecIndicatorEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMsetSerialLogSettingEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_FIMsetSwVersionEvent` | event | 6 | 0 | 2 | 4 |

### HMI

122 classes · 108 event classes · 54 sender fns · 1 static accessor · 2 receiver classes · 326 virtual methods · 489 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_HMIExtIF::NotifyCdcDeviceStatusEvent`, `IPI_HMIExtIF::NotifyIPodDeviceStatusEvent`, `IPI_HMIExtIF::NotifyMtpDeviceStatusEvent`, `IPI_HMIExtIF::NotifySdNaviStatusEvent`, `IPI_HMIExtIF::NotifySdStorageStatusEvent`, `IPI_HMIExtIF::NotifyUsbStorageStatusEvent`, `IPI_HMIExtIF::NotifyUsbStorageStatusEvent2`, `IPI_HMIManager::Beep`, `IPI_HMIManager::CancelTPVoiceOutput`, `IPI_HMIManager::CancelVoiceOutput`, `IPI_HMIManager::ChangeVoiceOutputMute`, `IPI_HMIManager::DisplayModeUpdate`, `IPI_HMIManager::EchoCancelerRes`, `IPI_HMIManager::GetSoundInStatus`, `IPI_HMIManager::GetSoundOutStatus`, `IPI_HMIManager::GetSoundOutStatusWithMute`, `IPI_HMIManager::GetSpeechInfo`, `IPI_HMIManager::IncomingCall`, `IPI_HMIManager::InformationSourceChange`, `IPI_HMIManager::InformationSourceChangeRes`, `IPI_HMIManager::MBCallMuteRequest`, `IPI_HMIManager::MICMuteChangeRes`, `IPI_HMIManager::NotifyASRDictionarySaved`, `IPI_HMIManager::NotifyAndroidDeviceInfoUpdateEvent`, `IPI_HMIManager::NotifyAppPaneLiveIconUpdateEvent`, `IPI_HMIManager::NotifyAppStateChange`, `IPI_HMIManager::NotifyApplicationStateEvent`, `IPI_HMIManager::NotifyBackUPDataFin`, `IPI_HMIManager::NotifyChangeCIEvent`, `IPI_HMIManager::NotifyChangeParameterEvent`, `IPI_HMIManager::NotifyDeactivateNaviFinEvent`, `IPI_HMIManager::NotifyEWOccur`, `IPI_HMIManager::NotifyIOSDeviceInfoUpdateEvent`, `IPI_HMIManager::NotifyImportEndEvent`, `IPI_HMIManager::NotifyImportStartEvent`, `IPI_HMIManager::NotifyInOutSuspend`, `IPI_HMIManager::NotifyInOutSuspendEnd`, `IPI_HMIManager::NotifyInfoSourceChange`, `IPI_HMIManager::NotifyIniFin`, `IPI_HMIManager::NotifyKeyLockEvent`, `IPI_HMIManager::NotifyMSFilesUpdated`, `IPI_HMIManager::NotifyQtApplicationAbnormalEndEvent`, `IPI_HMIManager::NotifyRmtCtlEvent`, `IPI_HMIManager::NotifyRotaryCtlEvent`, `IPI_HMIManager::NotifySoundMixSetting`, `IPI_HMIManager::NotifySpeechInfoGot`, `IPI_HMIManager::NotifyStartUpdateSpeechEvent`, `IPI_HMIManager::NotifyStopUpdateSpeechEvent`, `IPI_HMIManager::NotifyTTSStartUpdateSpeechEvent`, `IPI_HMIManager::NotifyUserProfileReadyEvent`, `IPI_HMIManager::NotifyUserProfileSetFinEvent`, `IPI_HMIManager::NotifyVRDictionaryUpdate`, `IPI_HMIManager::NotifyVRSyncInfo`, `IPI_HMIManager::OutPutConfirmationRequest`

**Receiver classes:** `IPI_HMIReplyEventReceiver`, `IPI_HMIRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_HMIReplyEventReceiver` (20): `OnIPI_HMINotifyCdcDeviceStatusEvent`, `OnIPI_HMINotifySdNaviStatusEvent`, `OnIPI_HMINotifyUsbStorageStatusEvent2`, `OnIPI_HMIReplyAndroidDeviceInfoEvent`, `OnIPI_HMIReplyAndroidDeviceInfoUpdateEvent`, `OnIPI_HMIReplyCdcDeviceStatusEvent`, `OnIPI_HMIReplyConfirmQtAppSettingsFileEvent`, `OnIPI_HMIReplyEntryDeviceCountEvent`, `OnIPI_HMIReplyEntryDeviceInfoEvent`, `OnIPI_HMIReplyIOSDeviceInfoEvent`, `OnIPI_HMIReplyInstallCheckEvent`, `OnIPI_HMIReplyOutPutConfirmationEvent`, `OnIPI_HMIReplyQtApplicationUpdatePrepareEvent`, `OnIPI_HMIReplyReStartReadSpeechEvent`, `OnIPI_HMIReplySdNaviStatusEvent`, `OnIPI_HMIReplyStartUpdateSpeechEvent`, `OnIPI_HMIReplyStopReadSpeechEvent`, `OnIPI_HMIReplyTTSStartUpdateSpeechEvent`, `OnIPI_HMIReplyUsbStorageStatusEvent2`, `OnIPI_HMITPVoiceOutputFinEvent`
    - `IPI_HMIRequestEventReceiver` (45): `OnIPI_HMIASRDictionarySavedEvent`, `OnIPI_HMICancelTPVoiceOutputEvent`, `OnIPI_HMIGetSpeechInfoEvent`, `OnIPI_HMINotifyAndroidDeviceInfoUpdateEvent`, `OnIPI_HMINotifyAppPaneLiveIconUpdateEvent`, `OnIPI_HMINotifyAppStateChangeEvent`, `OnIPI_HMINotifyApplicationStateEvent`, `OnIPI_HMINotifyDeactivateNaviFinEvent`, `OnIPI_HMINotifyEWOccurEvent`, `OnIPI_HMINotifyIOSDeviceInfoUpdateEvent`, `OnIPI_HMINotifyImportEndEvent`, `OnIPI_HMINotifyImportStartEvent`, `OnIPI_HMINotifyMSFilesUpdatedEvent`, `OnIPI_HMINotifyQtApplicationAbnormalEndEvent`, `OnIPI_HMINotifyStartUpdateSpeechEvent`, `OnIPI_HMINotifyStopUpdateSpeechEvent`, `OnIPI_HMINotifyTTSStartUpdateSpeechEvent`, `OnIPI_HMINotifyUserProfileReadyEvent`, `OnIPI_HMINotifyUserProfileSetFinEvent`, `OnIPI_HMIRequestAllEntryDeviceInfoEvent`, `OnIPI_HMIRequestAndroidDeviceInfoEvent`, `OnIPI_HMIRequestConfirmQtAppSettingsFileEvent`, `OnIPI_HMIRequestDataResetStartEvent`, `OnIPI_HMIRequestGetAudioVolumeAllEvent`, `OnIPI_HMIRequestGetAudioVolumeEvent`, `OnIPI_HMIRequestIOSDeviceInfoEvent`, `OnIPI_HMIRequestIPActivityChangeEvent`, `OnIPI_HMIRequestInfoSrcProhibitCancelEvent`, `OnIPI_HMIRequestInfoSrcProhibitEvent`, `OnIPI_HMIRequestInstallCheckEvent`, `OnIPI_HMIRequestQtAppRestartEvent`, `OnIPI_HMIRequestQtApplicationInfoUpdateEvent`, `OnIPI_HMIRequestQtApplicationUpdatePrepareEvent`, `OnIPI_HMIRequestReStartReadSpeechEvent`, `OnIPI_HMIRequestSetAudioVolumeEvent`, `OnIPI_HMIRequestStartUpCarPlayEvent`, `OnIPI_HMIRequestStopReadSpeechEvent`, `OnIPI_HMIRequestTPVoiceOutputEvent`, `OnIPI_HMISaveASRDictionaryEvent`, `OnIPI_HMISoundMixSettingEvent`, `OnIPI_HMISpeechInfoGotEvent`, `OnIPI_HMIStartCameraSwitchingTimeEvent`, `OnIPI_HMISubscribeNotifyCdcDeviceEvent`, `OnIPI_HMISubscribeNotifyUsbStorageEvent2`, `OnIPI_HMIUserProfileChangeEvent`

**Reply event classes (19):** `IPI_HMIReplyAndroidDeviceInfoEvent`, `IPI_HMIReplyAndroidDeviceInfoUpdateEvent`, `IPI_HMIReplyCdcDeviceStatusEvent`, `IPI_HMIReplyConfirmQtAppSettingsFileEvent`, `IPI_HMIReplyEntryDeviceCountEvent`, `IPI_HMIReplyEntryDeviceInfoEvent`, `IPI_HMIReplyEvent`, `IPI_HMIReplyIOSDeviceInfoEvent`, `IPI_HMIReplyIPodDeviceStatusEvent`, `IPI_HMIReplyInstallCheckEvent`, `IPI_HMIReplyMtpDeviceStatusEvent`, `IPI_HMIReplyOutPutConfirmationEvent`, `IPI_HMIReplyQtApplicationUpdatePrepareEvent`, `IPI_HMIReplyReStartReadSpeechEvent`, `IPI_HMIReplySdStorageStatusEvent`, `IPI_HMIReplyStartUpdateSpeechEvent`, `IPI_HMIReplyStopReadSpeechEvent`, `IPI_HMIReplyTTSStartUpdateSpeechEvent`, `IPI_HMIReplyUsbStorageStatusEvent`

**Notify event classes (35):** `IPI_HMINotifyAndroidDeviceInfoUpdateEvent`, `IPI_HMINotifyAppPaneLiveIconUpdateEvent`, `IPI_HMINotifyAppStateChangeEvent`, `IPI_HMINotifyApplicationStateEvent`, `IPI_HMINotifyCdcDeviceStatusEvent`, `IPI_HMINotifyChangeCIEvent`, `IPI_HMINotifyChangeParameterEvent`, `IPI_HMINotifyDeactivateNaviFinEvent`, `IPI_HMINotifyEWOccurEvent`, `IPI_HMINotifyIOSDeviceInfoUpdateEvent`, `IPI_HMINotifyIPodDeviceStatusEvent`, `IPI_HMINotifyImportEndEvent`, `IPI_HMINotifyImportStartEvent`, `IPI_HMINotifyInOutSuspendEndEvent`, `IPI_HMINotifyInOutSuspendEvent`, `IPI_HMINotifyInfoSourceChangeEvent`, `IPI_HMINotifyMSFilesUpdatedEvent`, `IPI_HMINotifyMtpDeviceStatusEvent`, `IPI_HMINotifyQtApplicationAbnormalEndEvent`, `IPI_HMINotifyRmtCtlEvent`, `IPI_HMINotifyRotaryCtlEvent`, `IPI_HMINotifySdStorageStatusEvent`, `IPI_HMINotifyStartUpdateSpeechEvent`, `IPI_HMINotifyStopUpdateSpeechEvent`, `IPI_HMINotifyTTSStartUpdateSpeechEvent`, `IPI_HMINotifyUsbStorageStatusEvent`, `IPI_HMINotifyUserProfileReadyEvent`, `IPI_HMINotifyUserProfileSetFinEvent`, `IPI_HMISubscribeNotifyCdcDeviceEvent`, `IPI_HMISubscribeNotifyIPodDeviceEvent`, `IPI_HMISubscribeNotifyMtpDeviceEvent`, `IPI_HMISubscribeNotifySdStorageEvent`, `IPI_HMISubscribeNotifyUsbStorageEvent`, `IPI_HMI_NotifyBackUPDataFinEvent`, `IPI_HMI_NotifyIniFinEvent`

???+ info "All 122 classes in HMI"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_HMI_NotifyBackUPDataFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMI_NotifyIniFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIASRDictionarySavedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIBeepEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMICancelTPVoiceOutputEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMICancelVoiceOutputEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIChangeVoiceOutputMuteEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIDisplayModeUpdateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIEchoCancelerEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIExtIF` | service/IF | 15 | 7 | 3 | 3 |
    | `IPI_HMIExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_HMIGetSoundInStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIGetSoundOutStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIGetSpeechInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIIncomingCallEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIInformationSourceChangeEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIInformationSourceChangeResEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIIPNetworkStatusEvent` | event | 5 | 0 | 0 | 5 |
    | `IPI_HMIIPNetworkUsbDeviceInfo` | support | 5 | 0 | 0 | 5 |
    | `IPI_HMIIPodDevice` | support | 20 | 0 | 1 | 5 |
    | `IPI_HMIIPodMessage` | support | 8 | 0 | 0 | 5 |
    | `IPI_HMIIPodSettingInfo` | support | 2 | 0 | 0 | 1 |
    | `IPI_HMIKeyLockEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIManager` | service/IF | 51 | 47 | 0 | 3 |
    | `IPI_HMIMICMuteChangeResEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIMtpNotifyConnection` | support | 5 | 0 | 0 | 5 |
    | `IPI_HMINotifyAndroidDeviceInfoUpdateEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyApplicationStateEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyAppPaneLiveIconUpdateEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyAppStateChangeEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_HMINotifyCdcDeviceStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyChangeCIEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyChangeParameterEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyDeactivateNaviFinEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyEWOccurEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyImportEndEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyImportStartEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyInfoSourceChangeEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyInOutSuspendEndEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyInOutSuspendEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyIOSDeviceInfoUpdateEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyIPodDeviceStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyMSFilesUpdatedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyMtpDeviceStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyQtApplicationAbnormalEndEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMINotifyRmtCtlEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyRotaryCtlEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifySdStorageStatusEvent` | event | 9 | 0 | 4 | 5 |
    | `IPI_HMINotifyStartUpdateSpeechEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyStopUpdateSpeechEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyTTSStartUpdateSpeechEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyUsbStorageStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyUsbStorageStatusEvent2` | support | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyUserProfileReadyEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMINotifyUserProfileSetFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIOutPutConfirmationEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIPrepVoiceOutputEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRepFinishRestartEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIReplyAndroidDeviceInfoEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_HMIReplyAndroidDeviceInfoUpdateEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplyCdcDeviceStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIReplyConfirmQtAppSettingsFileEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_HMIReplyEntryDeviceCountEvent` | event | 7 | 0 | 3 | 4 |
    | `IPI_HMIReplyEntryDeviceInfoEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIReplyEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_HMIReplyEventReceiver` | receiver | 23 | 0 | 20 | 3 |
    | `IPI_HMIReplyInstallCheckEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplyIOSDeviceInfoEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_HMIReplyIPodDeviceStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIReplyMtpDeviceStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIReplyOutPutConfirmationEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplyQtApplicationUpdatePrepareEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIReplyReStartReadSpeechEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplySdStorageStatusEvent` | event | 9 | 0 | 4 | 5 |
    | `IPI_HMIReplyStartUpdateSpeechEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplyStopReadSpeechEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplyTTSStartUpdateSpeechEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIReplyUsbStorageStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIReplyUsbStorageStatusEvent2` | support | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestAllEntryDeviceInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestAndroidDeviceInfoEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIRequestConfirmQtAppSettingsFileEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIRequestDataResetStartEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIRequestDiagCommandToHmiEvent` | event | 10 | 0 | 2 | 4 |
    | `IPI_HMIRequestEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_HMIRequestEventReceiver` | receiver | 48 | 0 | 45 | 3 |
    | `IPI_HMIRequestGetAudioVolumeAllEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestGetAudioVolumeEvent` | event | 7 | 0 | 3 | 4 |
    | `IPI_HMIRequestInfoSrcProhibitCancelEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestInfoSrcProhibitEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestInstallCheckEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestIOSDeviceInfoEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIRequestIPActivityChangeEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIRequestMBCallEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestModeStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestQtApplicationInfoUpdateEvent` | event | 13 | 0 | 2 | 4 |
    | `IPI_HMIRequestQtApplicationUpdatePrepareEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIRequestQtAppRestartEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_HMIRequestReStartReadSpeechEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestSetAudioVolumeEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestStartUpCarPlayEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestStopReadSpeechEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestTPVoiceOutputEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIRequestVoiceOutputEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISaveASRDictionaryEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISendCommandEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISoundInStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISoundMixSettingEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISoundOutStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISpeechInfoGotEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIStartCameraSwitchingTimeEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIStorageDevice` | support | 5 | 0 | 0 | 5 |
    | `IPI_HMISubscribeNotifyCdcDeviceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISubscribeNotifyIPodDeviceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISubscribeNotifyMtpDeviceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISubscribeNotifySdStorageEvent` | event | 7 | 0 | 2 | 5 |
    | `IPI_HMISubscribeNotifyUsbStorageEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMISubscribeNotifyUsbStorageEvent2` | support | 6 | 0 | 2 | 4 |
    | `IPI_HMITPVoiceOutputFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIUserProfileChangeEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIVoiceOutputFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_HMIVoiceOutputMuteChangedEvent` | event | 6 | 0 | 2 | 4 |

### ICD

9 classes · 4 event classes · 1 sender fn · 1 static accessor · 2 receiver classes · 6 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_ICDExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_ICDReplyEventReceiver`, `IPI_ICDRequestEventReceiver`

**Reply event classes (1):** `IPI_ICDReplyEvent`

???+ info "All 9 classes in ICD"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_ICD` | service/IF | 4 | 0 | 0 | 3 |
    | `IPI_ICDExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_ICDExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_ICDReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_ICDReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_ICDRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_ICDRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_ICDRequestYYYYEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ICDXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### MAPUPDATE

31 classes · 25 event classes · 20 sender fns · 1 static accessor · 2 receiver classes · 73 virtual methods · 119 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_MapUpdate::AllMapVersionRequest`, `IPI_MapUpdate::FinChangeUserDataEvent`, `IPI_MapUpdate::MapUpdateActivateMap`, `IPI_MapUpdate::MapUpdateBackUpInit`, `IPI_MapUpdate::MapUpdateBackUpInit2`, `IPI_MapUpdate::MapUpdateNotifyInstall`, `IPI_MapUpdate::MapUpdateNotifyInstallCancel`, `IPI_MapUpdate::MapUpdateProtect`, `IPI_MapUpdate::MapUpdateRequestMapAvailable`, `IPI_MapUpdate::MapUpdateRequestMapDisplay`, `IPI_MapUpdate::MapUpdateRequestMapRegionInfo`, `IPI_MapUpdate::NotifySpeechDBInstallEnd`, `IPI_MapUpdate::NotifyStopReadMapFinished`, `IPI_MapUpdateExtIF::MapUpdateReplyMapAvailable`, `IPI_MapUpdateExtIF::MapUpdateReplyMapDisplay`, `IPI_MapUpdateExtIF::MapUpdateReplyMapRegionInfo`, `IPI_MapUpdateExtIF::NotifyMapAvailableEvent`, `IPI_MapUpdateExtIF::NotifyMapStatusEvent`, `IPI_MapUpdateExtIF::NotifyMapUnavailableEvent`, `IPI_MapUpdateExtIF::NotifyMapUpdateEvent`

**Receiver classes:** `IPI_MapUpdateReplyEventReceiver`, `IPI_MapUpdateRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_MapUpdateReplyEventReceiver` (8): `OnIPI_MapUpdateReplyInstallPermissionDataServerEvent`, `OnIPI_MapUpdateReplyMapAvailableEvent`, `OnIPI_MapUpdateReplyMapDisplayEvent`, `OnIPI_MapUpdateReplyMapRegionInfoEvent`, `OnIPI_NotifyMapAvailableEvent`, `OnIPI_NotifyMapStatusEvent`, `OnIPI_NotifyMapUnavailableEvent`, `OnIPI_NotifyMapUpdateEvent`
    - `IPI_MapUpdateRequestEventReceiver` (14): `OnIPI_MapUpdateFIMActivateMapEvent`, `OnIPI_MapUpdateFIMAllMapVersionRequestEvent`, `OnIPI_MapUpdateFIMBackUpInit2Event`, `OnIPI_MapUpdateFIMBackUpInitEvent`, `OnIPI_MapUpdateFIMCopyProtectionEvent`, `OnIPI_MapUpdateNotifyInstallCancelEvent`, `OnIPI_MapUpdateNotifyInstallEvent`, `OnIPI_MapUpdateNotifySpeechDBInstallEndEvent`, `OnIPI_MapUpdateNotifyStopReadMapFinishedEvent`, `OnIPI_MapUpdateRequestDiagCommandToMapUpdateEvent`, `OnIPI_MapUpdateRequestInstallPermissionDataServerEvent`, `OnIPI_MapUpdateRequestMapAvailableEvent`, `OnIPI_MapUpdateRequestMapDisplayEvent`, `OnIPI_MapUpdateRequestMapRegionInfoEvent`

**Reply event classes (5):** `IPI_MapUpdateReplyEvent`, `IPI_MapUpdateReplyInstallPermissionDataServerEvent`, `IPI_MapUpdateReplyMapAvailableEvent`, `IPI_MapUpdateReplyMapDisplayEvent`, `IPI_MapUpdateReplyMapRegionInfoEvent`

**Notify event classes (8):** `IPI_MapUpdateNotifyInstallCancelEvent`, `IPI_MapUpdateNotifyInstallEvent`, `IPI_MapUpdateNotifyMapAvailableEvent`, `IPI_MapUpdateNotifyMapStatusEvent`, `IPI_MapUpdateNotifyMapUnavailableEvent`, `IPI_MapUpdateNotifyMapUpdateEvent`, `IPI_MapUpdateNotifySpeechDBInstallEndEvent`, `IPI_MapUpdateNotifyStopReadMapFinishedEvent`

???+ info "All 31 classes in MAPUPDATE"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_MapUpdate` | service/IF | 17 | 13 | 0 | 3 |
    | `IPI_MapUpdateExtIF` | service/IF | 10 | 7 | 0 | 3 |
    | `IPI_MapUpdateExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_MapUpdateFIMActivateMapEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_MapUpdateFIMAllMapVersionRequestEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateFIMBackUpInit2Event` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateFIMBackUpInitEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateFIMCopyProtectionEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_MapUpdateFinChangeUserDataEvent` | event | 7 | 0 | 3 | 4 |
    | `IPI_MapUpdateNotifyInstallCancelEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifyInstallEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifyMapAvailableEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifyMapStatusEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifyMapUnavailableEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifyMapUpdateEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifySpeechDBInstallEndEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateNotifyStopReadMapFinishedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateRegionInfo` | support | 4 | 0 | 0 | 4 |
    | `IPI_MapUpdateReplyEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_MapUpdateReplyEventReceiver` | receiver | 11 | 0 | 8 | 3 |
    | `IPI_MapUpdateReplyInstallPermissionDataServerEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateReplyMapAvailableEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateReplyMapDisplayEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateReplyMapRegionInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateRequestDiagCommandToMapUpdateEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateRequestEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_MapUpdateRequestEventReceiver` | receiver | 17 | 0 | 14 | 3 |
    | `IPI_MapUpdateRequestInstallPermissionDataServerEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateRequestMapAvailableEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateRequestMapDisplayEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MapUpdateRequestMapRegionInfoEvent` | event | 6 | 0 | 2 | 4 |

### MIRRORLINK

24 classes · 19 event classes · 12 sender fns · 1 static accessor · 2 receiver classes · 36 virtual methods · 103 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_MirrorLink::GetMLAppCatFilterData`, `IPI_MirrorLink::GetMLAppDetail`, `IPI_MirrorLink::GetMLAppList`, `IPI_MirrorLink::GetMLDAPStatusData`, `IPI_MirrorLink::GetMLRTPClientData`, `IPI_MirrorLink::GetMLRTPClientStatus`, `IPI_MirrorLink::GetMLUSBData`, `IPI_MirrorLink::GetMLVNCClientData`, `IPI_MirrorLink::GetMLVNCClientStatus`, `IPI_MirrorLink::GetMLVNCServerData`, `IPI_MirrorLink::NotifyA2DPStatus`, `IPI_MirrorLink::NotifyIpReset`

**Receiver classes:** `IPI_MirrorLinkReplyEventReceiver`, `IPI_MirrorLinkRequestEventReceiver`

**Reply event classes (1):** `IPI_MirrorLinkReplyEvent`

**Notify event classes (2):** `IPI_ML_NotifyA2DPStatusEvent`, `IPI_ML_NotifyIpResetEvent`

???+ info "All 24 classes in MIRRORLINK"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_MIRIpResetedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MirrorLink` | service/IF | 16 | 12 | 0 | 3 |
    | `IPI_MirrorLinkExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_MirrorLinkExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_MirrorLinkReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_MirrorLinkReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_MirrorLinkRequestDiagCommandToMirrorLinkEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_MirrorLinkRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_MirrorLinkRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_ML_GetMLAppCatFilterEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLAppDetailEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLAppListEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLDAPStatusDataEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLRTPClientDataEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLRTPClientStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLUSBDataEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLVNCClientDataEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLVNCClientStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_GetMLVNCServerDataEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_NotifyA2DPStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_NotifyIpResetEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_RequestStartEndAudioSourceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_SetMLAppCatFilterEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_ML_SetMLVNCClientDataEvent` | event | 6 | 0 | 2 | 4 |

### MISC

13 classes · 8 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 14 virtual methods · 71 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Misc::NotifyDisplayPanelInfo`, `IPI_Misc::NotifyDisplayRearCameraFin`, `IPI_Misc::NotifyEcoUploadCompleted`, `IPI_Misc::NotifyWarningLampUploadCompleted`

**Receiver classes:** `IPI_MiscReplyEventReceiver`, `IPI_MiscRequestEventReceiver`

**Reply event classes (1):** `IPI_MiscReplyEvent`

**Notify event classes (3):** `IPI_MiscNotifyDisplayRearCameraFinEvent`, `IPI_MiscNotifyEcoUploadCompletedEvent`, `IPI_MiscNotifyWarningLampUploadCompletedEvent`

???+ info "All 13 classes in MISC"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Misc` | service/IF | 8 | 4 | 0 | 3 |
    | `IPI_MiscDisplayPanelInfoEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_MiscExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_MiscExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_MiscNotifyDisplayRearCameraFinEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_MiscNotifyEcoUploadCompletedEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_MiscNotifyWarningLampUploadCompletedEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_MiscReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_MiscReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_MiscRequestEcoDataEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_MiscRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_MiscRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_MiscRequestWarningLampDataEvent` | event | 9 | 0 | 2 | 6 |

### MSG

21 classes · 16 event classes · 8 sender fns · 0 static accessors · 2 receiver classes · 34 virtual methods · 119 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_MSG::GetInstance`, `IPI_MSG::InformationSourceChange`, `IPI_MSGExtIF::NotifyResponseConfirmProfileDown`, `IPI_MSGExtIF::NotifyResponseEndMBeCall`, `IPI_MSGExtIF::NotifyResponseMsgDownload`, `IPI_MSGExtIF::NotifyResponseReadySMS`, `IPI_MSGExtIF::NotifyResponseSendSMS`, `IPI_MSGExtIF::NotifyResponseStartMBeCall`

**Receiver classes:** `IPI_MSGReplyEventReceiver`, `IPI_MSGRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_MSGReplyEventReceiver` (1): `OnIPI_MSGResponseConfirmProfileDownEvent`
    - `IPI_MSGRequestEventReceiver` (3): `OnIPI_MSGInformationSourceChangeEvent`, `OnIPI_MSGRequestConfirmProfileDownEvent`, `OnIPI_MSGRequestDiagCommandToMsgEvent`

**Reply event classes (1):** `IPI_MSGReplyEvent`

???+ info "All 21 classes in MSG"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_MSG` | service/IF | 5 | 2 | 0 | 3 |
    | `IPI_MSGExtIF` | service/IF | 11 | 6 | 0 | 5 |
    | `IPI_MSGExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_MSGInformationSourceChangeEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_MSGReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_MSGReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_MSGRequestConfirmProfileDownEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_MSGRequestDiagCommandToMsgEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_MSGRequestEndMBeCallEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_MSGRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_MSGRequestEventReceiver` | receiver | 8 | 0 | 3 | 5 |
    | `IPI_MSGRequestMsgDownloadEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_MSGRequestReadySMSEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_MSGRequestSendSMSEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_MSGRequestStartMBeCallEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_MSGResponseConfirmProfileDownEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_MSGResponseEndMBeCallEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_MSGResponseMsgDownloadEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_MSGResponseReadySMSEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_MSGResponseSendSMSEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_MSGResponseStartMBeCallEvent` | event | 9 | 0 | 2 | 6 |

### NAVI

81 classes · 67 event classes · 29 sender fns · 1 static accessor · 2 receiver classes · 187 virtual methods · 465 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Navi::CancelGetCompleteRouteInfo`, `IPI_Navi::DeactivateNavi`, `IPI_Navi::GetCompleteRouteInfo`, `IPI_Navi::GetCurrentGPS`, `IPI_Navi::GetDestination`, `IPI_Navi::GetEstimatedArrivalTime`, `IPI_Navi::GetItineraryInfo`, `IPI_Navi::GetMapFavoriteInitialInfo`, `IPI_Navi::GetNaviStatus`, `IPI_Navi::GetRoute`, `IPI_Navi::GetRoutePoints`, `IPI_Navi::ImportDestAndRoutes`, `IPI_Navi::NotifyAudioStatusChange`, `IPI_Navi::NotifyBrowsingExit`, `IPI_Navi::NotifyChangeTpegUrl`, `IPI_Navi::NotifyGetCompleteTpegUrl`, `IPI_Navi::NotifyLowFuel`, `IPI_Navi::NotifyReStartReadMap`, `IPI_Navi::NotifyWarnForDrvr`, `IPI_Navi::OutPutConfirmationEventRes`, `IPI_NaviExtIF::NotifyADASMessage`, `IPI_NaviExtIF::NotifyCurrPosUpdated`, `IPI_NaviExtIF::NotifyExistenceAddressChecked`, `IPI_NaviExtIF::NotifyLocDiagInfo`, `IPI_NaviExtIF::NotifyLocationDataInformation`, `IPI_NaviExtIF::NotifyLocationInformation`, `IPI_NaviExtIF::NotifyMBDealerShipChanged`, `IPI_NaviExtIF::NotifyMapStatusChanged`, `IPI_NaviExtIF::NotifyVehicleDataInformation`

**Receiver classes:** `IPI_NaviReplyEventReceiver`, `IPI_NaviRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_NaviReplyEventReceiver` (21): `OnIPI_NaviADASMessageEvent`, `OnIPI_NaviExistenceAddressCheckedEvent`, `OnIPI_NaviLocDiagInfoEvent`, `OnIPI_NaviLocationDataInformationEvent`, `OnIPI_NaviLocationInformationEvent`, `OnIPI_NaviMBDealerShipChangedEvent`, `OnIPI_NaviReplyGetCompleteRouteInfo`, `OnIPI_NaviReplyGetCurrentGPS`, `OnIPI_NaviReplyGetDestination`, `OnIPI_NaviReplyGetEstimatedArrivalTime`, `OnIPI_NaviReplyGetItineraryInfo`, `OnIPI_NaviReplyGetMapFavoriteInitialInfo`, `OnIPI_NaviReplyGetNaviStatus`, `OnIPI_NaviReplyGetRoute`, `OnIPI_NaviReplyGetRoutePoints`, `OnIPI_NaviReplyImportDestAndRoutes`, `OnIPI_NaviReplyNaviSoftwareVersionEvent`, `OnIPI_NaviReplySetDestination`, `OnIPI_NaviReplySetItineraryInfo`, `OnIPI_NaviReplySetRoute`, `OnIPI_NaviVehicleDataInformationEvent`
    - `IPI_NaviRequestEventReceiver` (27): `OnIPI_NaviCancelGetCompleteRouteInfo`, `OnIPI_NaviCheckExistenceAddressEvent`, `OnIPI_NaviDeactivateNavi`, `OnIPI_NaviGetCompleteRouteInfo`, `OnIPI_NaviGetCurrentGPS`, `OnIPI_NaviGetDestination`, `OnIPI_NaviGetEstimatedArrivalTime`, `OnIPI_NaviGetItineraryInfo`, `OnIPI_NaviGetMapFavoriteInitialInfo`, `OnIPI_NaviGetNaviStatus`, `OnIPI_NaviGetRoute`, `OnIPI_NaviGetRoutePoints`, `OnIPI_NaviImportDestAndRoutes`, `OnIPI_NaviNotifyBrowsingExit`, `OnIPI_NaviNotifyChangeTpegUrlEvent`, `OnIPI_NaviNotifyGetCompleteTpegUrl`, `OnIPI_NaviNotifyLowFuel`, `OnIPI_NaviNotifyReStartReadMapEvent`, `OnIPI_NaviNotifyWarnForDrvr`, `OnIPI_NaviRequestDiagCommandToNavi`, `OnIPI_NaviRequestNaviSoftwareVersionEvent`, `OnIPI_NaviRequestStopReadMapEvent`, `OnIPI_NaviSetDestination`, `OnIPI_NaviSetItineraryInfo`, `OnIPI_NaviSetRoute`, `OnIPI_NaviStartSensorRecord`, `OnIPI_NaviStopSensorRecord`

**Reply event classes (20):** `IPI_NaviAddressInfoReplyEvent`, `IPI_NaviExchangeDataReplyEvent`, `IPI_NaviExchangeStartReplyEvent`, `IPI_NaviGPSIntervalSettingReplyEvent`, `IPI_NaviGPSNotificationStartStopReplyEvent`, `IPI_NaviReplyEvent`, `IPI_NaviReplyGetCompleteRouteInfoEvent`, `IPI_NaviReplyGetCurrentGPSEvent`, `IPI_NaviReplyGetDestinationEvent`, `IPI_NaviReplyGetEstimatedArrivalTimeEvent`, `IPI_NaviReplyGetItineraryInfoEvent`, `IPI_NaviReplyGetMapFavoriteInitialInfoEvent`, `IPI_NaviReplyGetNaviStatusEvent`, `IPI_NaviReplyGetRouteEvent`, `IPI_NaviReplyGetRoutePointsEvent`, `IPI_NaviReplyImportDestAndRoutesEvent`, `IPI_NaviReplyNaviSoftwareVersionEvent`, `IPI_NaviReplySetDestinationEvent`, `IPI_NaviReplySetItineraryInfoEvent`, `IPI_NaviReplySetRouteEvent`

**Notify event classes (6):** `IPI_NaviNotifyBrowsingExitEvent`, `IPI_NaviNotifyChangeTpegUrlEvent`, `IPI_NaviNotifyGetCompleteTpegUrlEvent`, `IPI_NaviNotifyLowFuelEvent`, `IPI_NaviNotifyReStartReadMapEvent`, `IPI_NaviNotifyWarnForDrvrEvent`

???+ info "All 81 classes in NAVI"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Navi` | service/IF | 24 | 20 | 0 | 3 |
    | `IPI_NAVI_AudioStatusChangeEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NAVI_OutPutConfirmationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NAVI_TPEG_URL_INFO` | support | 4 | 0 | 0 | 4 |
    | `IPI_NaviADASMessageEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_NaviAddressInfoReplyEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_NaviAddressInfoRequestEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviCancelGetCompleteRouteInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviCheckExistenceAddressEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_NaviCheckExistenceAddressInfo` | support | 10 | 0 | 1 | 5 |
    | `IPI_NaviContainerInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_NaviContainerInfoLinkID` | support | 6 | 0 | 1 | 5 |
    | `IPI_NaviContainerInfoMapInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_NaviCruiseInfoUploadedEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviCurrPos` | support | 13 | 0 | 1 | 5 |
    | `IPI_NaviCurrPosUpdatedEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviDeactivateNaviEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviExchangeAbortEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NaviExchangeDataEvent` | event | 14 | 0 | 2 | 6 |
    | `IPI_NaviExchangeDataReplyEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_NaviExchangeStartEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_NaviExchangeStartReplyEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_NaviExistenceAddressCheckedEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_NaviExistenceAddressCheckedInfo` | support | 5 | 0 | 0 | 5 |
    | `IPI_NaviExtIF` | service/IF | 14 | 9 | 0 | 5 |
    | `IPI_NaviExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_NaviGetCompleteRouteInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetCruiseInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetCurrentGPSEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetDestinationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetEstimatedArrivalTimeEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetItineraryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetMapFavoriteInitialInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetNaviStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetRouteEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGetRoutePointsEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviGpgsvSentence` | support | 6 | 0 | 1 | 5 |
    | `IPI_NaviGpgsvSentenceList` | support | 9 | 0 | 1 | 5 |
    | `IPI_NaviGPSIntervalSettingReplyEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NaviGPSIntervalSettingRequestEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NaviGPSNotificationStartStopReplyEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_NaviGPSNotificationStartStopRequestEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NaviImportDestAndRoutesEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviLocationDataInformationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviLocationInformationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviLocDiagInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviMapStatusChangedEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_NaviMBDealerShipChangedEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NaviNotifyBrowsingExitEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviNotifyChangeTpegUrlEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviNotifyGetCompleteTpegUrlEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviNotifyLowFuelEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviNotifyReStartReadMapEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviNotifyWarnForDrvrEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_NaviReplyEventReceiver` | receiver | 26 | 0 | 21 | 5 |
    | `IPI_NaviReplyGetCompleteRouteInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetCurrentGPSEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetDestinationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetEstimatedArrivalTimeEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetItineraryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetMapFavoriteInitialInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetNaviStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetRouteEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyGetRoutePointsEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyImportDestAndRoutesEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplyNaviSoftwareVersionEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplySetDestinationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplySetItineraryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviReplySetRouteEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviRequestDiagCommandToNaviEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_NaviRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_NaviRequestEventReceiver` | receiver | 32 | 0 | 27 | 5 |
    | `IPI_NaviRequestNaviSoftwareVersionEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviRequestStopReadMapEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviSetDestinationEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviSetItineraryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviSetRouteEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviStartSensorRecordEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviStopSensorRecordEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NaviVehicleDataInformationEvent` | event | 8 | 0 | 2 | 6 |

### OTA

20 classes · 15 event classes · 7 sender fns · 1 static accessor · 2 receiver classes · 41 virtual methods · 87 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_OTAManager::NotifyChangeMapInfo`, `IPI_OTAManager::NotifyIPLMStatus`, `IPI_OTAManager::NotifyInstallStatus`, `IPI_OTAManager::NotifyInstallStatusEx`, `IPI_OTAManager::NotifyMapFavorite`, `IPI_OTAManager::NotifyMapVersion`, `IPI_OTAManager::NotifyQtAplStatus`

**Receiver classes:** `IPI_OTAManagerReplyEventReceiver`, `IPI_OTAManagerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_OTAManagerReplyEventReceiver` (10): `OnIPI_OTAInstallStatusEvent`, `OnIPI_OTAInstallStatusExEvent`, `OnIPI_OTANotifyChangeMapInfoEvent`, `OnIPI_OTANotifyIPLMStatusEvent`, `OnIPI_OTANotifyMapFavoriteEvent`, `OnIPI_OTANotifyMapVersionEvent`, `OnIPI_OTANotifyQtAplStatusEvent`, `OnIPI_OTAReplyInstallPermissionEvent`, `OnIPI_OTAReplyMapFavoriteInfoEvent`, `OnIPI_OTAReplyQtAppInfoEvent`
    - `IPI_OTAManagerRequestEventReceiver` (3): `OnIPI_OTARequestInstallPermissionEvent`, `OnIPI_OTARequestMapFavoriteInfoEvent`, `OnIPI_OTARequestQtAppInfoEvent`

**Reply event classes (4):** `IPI_OTAManagerReplyEvent`, `IPI_OTAReplyInstallPermissionEvent`, `IPI_OTAReplyMapFavoriteInfoEvent`, `IPI_OTAReplyQtAppInfoEvent`

**Notify event classes (5):** `IPI_OTANotifyChangeMapInfoEvent`, `IPI_OTANotifyIPLMStatusEvent`, `IPI_OTANotifyMapFavoriteEvent`, `IPI_OTANotifyMapVersionEvent`, `IPI_OTANotifyQtAplStatusEvent`

???+ info "All 20 classes in OTA"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_OTAInstallStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTAInstallStatusExEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTAManager` | service/IF | 11 | 7 | 0 | 3 |
    | `IPI_OTAManagerExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_OTAManagerExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_OTAManagerReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_OTAManagerReplyEventReceiver` | receiver | 15 | 0 | 10 | 5 |
    | `IPI_OTAManagerRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_OTAManagerRequestEventReceiver` | receiver | 8 | 0 | 3 | 5 |
    | `IPI_OTANotifyChangeMapInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTANotifyIPLMStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTANotifyMapFavoriteEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTANotifyMapVersionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTANotifyQtAplStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTAReplyInstallPermissionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTAReplyMapFavoriteInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTAReplyQtAppInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTARequestInstallPermissionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTARequestMapFavoriteInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_OTARequestQtAppInfoEvent` | event | 13 | 0 | 2 | 4 |

### PLAYER

13 classes · 8 event classes · 1 sender fn · 0 static accessors · 2 receiver classes · 26 virtual methods · 61 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_PlayerExtIF::NotifyVRDictionaryUpdate`

**Receiver classes:** `IPI_PlayerReplyEventReceiver`, `IPI_PlayerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_PlayerReplyEventReceiver` (2): `OnIPI_PlayerResponseReleaseResourceEvent`, `OnIPI_PlayerStopCDDB`

**Reply event classes (2):** `IPI_PlayerReplyEvent`, `IPI_PlayerReplyStopCDDBEvent`

???+ info "All 13 classes in PLAYER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_PLAYER` | support | 4 | 0 | 0 | 3 |
    | `IPI_Player_VRDictionaryUpdateEvent` | event | 14 | 0 | 7 | 6 |
    | `IPI_PlayerExtIF` | service/IF | 6 | 1 | 0 | 5 |
    | `IPI_PlayerExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_PlayerReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_PlayerReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_PlayerReplyStopCDDBEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_PlayerRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_PlayerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_PlayerRequestReleaseResourceEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_PlayerRequestStopCDDBEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_PlayerResponseReleaseResourceEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_PlayerRestartCDDBEvent` | event | 6 | 0 | 2 | 4 |

### QTARBITER

28 classes · 23 event classes · 17 sender fns · 1 static accessor · 2 receiver classes · 44 virtual methods · 161 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_QtArbiter::InformationSourceChange`, `IPI_QtArbiter::InformationSourceInterrupt`, `IPI_QtArbiter::NotifyADBStateUpdate`, `IPI_QtArbiter::NotifyAppSettingsUpdate`, `IPI_QtArbiter::NotifyChangeUnitFormat`, `IPI_QtArbiter::NotifyDataSharingSettingUpdate`, `IPI_QtArbiter::NotifyInstall`, `IPI_QtArbiter::NotifyInstallCancel`, `IPI_QtArbiter::NotifyNaviDestinationReached`, `IPI_QtArbiter::NotifyNaviStatus`, `IPI_QtArbiter::NotifyQtApplicationInfoUpdated`, `IPI_QtArbiter::NotifyRecentSource`, `IPI_QtArbiter::NotifyTouchEvent`, `IPI_QtArbiter::NotifyTripComputerDataUpdate`, `IPI_QtArbiterExtIF::NotifyActivateQtApplication`, `IPI_QtArbiterExtIF::NotifyDeactivateQtApplication`, `IPI_QtArbiterExtIF::NotifyQtApplicationId`

**Receiver classes:** `IPI_QtArbiterReplyEventReceiver`, `IPI_QtArbiterRequestEventReceiver`

**Reply event classes (1):** `IPI_QtArbiterReplyEvent`

**Notify event classes (15):** `IPI_QtArbiterNotifyADBStateUpdateEvent`, `IPI_QtArbiterNotifyActivateQtApplicationEvent`, `IPI_QtArbiterNotifyAppSettingsUpdateEvent`, `IPI_QtArbiterNotifyChangeUnitFormatEvent`, `IPI_QtArbiterNotifyDataSharingSettingUpdateEvent`, `IPI_QtArbiterNotifyDeactivateQtApplicationEvent`, `IPI_QtArbiterNotifyInstallCancelEvent`, `IPI_QtArbiterNotifyInstallEvent`, `IPI_QtArbiterNotifyNaviDestinationReachedEvent`, `IPI_QtArbiterNotifyNaviStatusEvent`, `IPI_QtArbiterNotifyQtApplicationIdEvent`, `IPI_QtArbiterNotifyQtApplicationInfoUpdatedEvent`, `IPI_QtArbiterNotifyRecentSourceEvent`, `IPI_QtArbiterNotifyTouchEvent`, `IPI_QtArbiterNotifyTripComputerDataUpdateEvent`

???+ info "All 28 classes in QTARBITER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_QtArbiter` | service/IF | 18 | 14 | 0 | 3 |
    | `IPI_QtArbiterExtIF` | service/IF | 8 | 3 | 0 | 5 |
    | `IPI_QtArbiterExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_QtArbiterInformationSourceChangeEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_QtArbiterInformationSourceInterruptEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyActivateQtApplicationEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyADBStateUpdateEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyAppSettingsUpdateEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyChangeUnitFormatEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyDataSharingSettingUpdateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyDeactivateQtApplicationEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyInstallCancelEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyInstallEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyNaviDestinationReachedEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyNaviStatusEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyQtApplicationIdEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyQtApplicationInfoUpdatedEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyRecentSourceEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyTouchEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_QtArbiterNotifyTripComputerDataUpdateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_QtArbiterReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_QtArbiterReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_QtArbiterRequestActivateQtApplicationEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_QtArbiterRequestDeactivateQtApplicationEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_QtArbiterRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_QtArbiterRequestQtApplicationIdEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_QtArbiterRequestResumeQtApplicationEvent` | event | 10 | 0 | 2 | 6 |

### RADIO

17 classes · 11 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 26 virtual methods · 92 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_RadioExtIF::NotifyAMFrequencyChanged`, `IPI_RadioExtIF::NotifyTAStatus`

**Receiver classes:** `IPI_RadioReplyEventReceiver`, `IPI_RadioRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_RadioReplyEventReceiver` (2): `OnIPI_RadioAMFrequencyChangedEvent`, `OnIPI_RadioReplyAMFrequencyChangedEvent`

**Reply event classes (2):** `IPI_RadioReplyAMFrequencyChangedEvent`, `IPI_RadioReplyEvent`

**Notify event classes (1):** `IPI_RadioNotifyTAStatusEvent`

???+ info "All 17 classes in RADIO"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Radio` | service/IF | 5 | 0 | 1 | 3 |
    | `IPI_RadioAMFrequencyChangedEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_RadioExtIF` | service/IF | 7 | 2 | 0 | 5 |
    | `IPI_RadioExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_RadioNotifyTAStatusEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_RadioReplyAMFrequencyChangedEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_RadioReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_RadioReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_RadioReqExDeviceDataResetEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_RadioRequestAMFrequencyEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_RadioRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_RadioRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_RadioRequestTAStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_RadioRequestYYYYEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_RadioStationInfo` | support | 10 | 0 | 1 | 5 |
    | `IPI_RadioStationInfoEvent` | event | 13 | 0 | 2 | 6 |
    | `IPI_RadioXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### RESOURCE

15 classes · 10 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 21 virtual methods · 83 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_ResourceManager::NotifyReleaseResource`, `IPI_ResourceManager::NotifyTileApplicationChange`

**Receiver classes:** `IPI_ResourceManagerReplyEventReceiver`, `IPI_ResourceManagerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_ResourceManagerReplyEventReceiver` (1): `OnIPI_ResourceManagerResponseMemoryResourceEvent`
    - `IPI_ResourceManagerRequestEventReceiver` (2): `OnIPI_ResourceManagerNotifyTileApplicationChangeEvent`, `OnIPI_ResourceManagerRequestMemoryResourceEvent`

**Reply event classes (1):** `IPI_ResourceManagerReplyEvent`

**Notify event classes (2):** `IPI_ResourceManagerNotifyReleaseResourceEvent`, `IPI_ResourceManagerNotifyTileApplicationChangeEvent`

???+ info "All 15 classes in RESOURCE"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_ResourceManager` | service/IF | 6 | 2 | 0 | 3 |
    | `IPI_ResourceManagerExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_ResourceManagerExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_ResourceManagerNotifyReleaseResourceEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_ResourceManagerNotifyTileApplicationChangeEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_ResourceManagerReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_ResourceManagerReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_ResourceManagerRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_ResourceManagerRequestEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_ResourceManagerRequestMemoryResourceEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_ResourceManagerRequestReleaseResourceEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_ResourceManagerRequestResourceEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_ResourceManagerResponseMemoryResourceEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_ResourceManagerResponseReleaseResourceEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_ResourceManagerResponseResourceEvent` | event | 11 | 0 | 2 | 6 |

### TEL

36 classes · 28 event classes · 16 sender fns · 1 static accessor · 2 receiver classes · 58 virtual methods · 206 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_TEL::NotifyDirInfo`, `IPI_TELExtIF::NotifyADBDownloadRejectStatus`, `IPI_TELExtIF::NotifyADBDownloadStatus`, `IPI_TELExtIF::NotifyADBMasterPhoneChange`, `IPI_TELExtIF::NotifyBTDConnectStatus`, `IPI_TELExtIF::NotifyBTDDisconnectStatus`, `IPI_TELExtIF::NotifyDownloadStop`, `IPI_TELExtIF::NotifyECallEntryInfo`, `IPI_TELExtIF::NotifyECallEntryUpdate`, `IPI_TELExtIF::NotifyGetLine`, `IPI_TELExtIF::NotifyLineAndRoamingStatus`, `IPI_TELExtIF::NotifyResponseConfirmDisconnectProfile`, `IPI_TELExtIF::NotifySCallEntryInfo`, `IPI_TELExtIF::NotifySCallEntryUpdate`, `IPI_TELExtIF::NotifyStartVCS`, `IPI_TELExtIF::NotifyTELDeviceListStatus`

**Receiver classes:** `IPI_TELReplyEventReceiver`, `IPI_TELRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_TELReplyEventReceiver` (2): `OnIPI_TELResponseConfirmDisconnectProfileEvent`, `OnIPI_TEL_ADBDownloadRejectStatusEvent`
    - `IPI_TELRequestEventReceiver` (1): `OnIPI_TELRequestConfirmDisconnectProfileEvent`

**Reply event classes (1):** `IPI_TELReplyEvent`

**Notify event classes (7):** `IPI_TELNotifyDirInfoEvent`, `IPI_TELNotifyDownloadStopEvent`, `IPI_TELNotifyECallEntryInfoEvent`, `IPI_TELNotifyECallEntryUpdateEvent`, `IPI_TELNotifyLineAndRoamingStatusEvent`, `IPI_TELNotifySCallEntryInfoEvent`, `IPI_TELNotifySCallEntryUpdateEvent`

???+ info "All 36 classes in TEL"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_TEL` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_TEL_ADBDownloadRejectStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_TEL_ADBDownloadStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_TEL_MasterPhoneChangeEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_TELAuthDevInfo` | support | 7 | 0 | 1 | 5 |
    | `IPI_TELAuthDevInfoObjList` | support | 13 | 0 | 0 | 5 |
    | `IPI_TELAuthDevInfoObjListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_TELConnectDeviceStatusEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_TELDeviceListStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_TELDisconnectDeviceStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_TELExtIF` | service/IF | 20 | 15 | 0 | 5 |
    | `IPI_TELExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_TELNotifyDirInfoEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_TELNotifyDownloadStopEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_TELNotifyECallEntryInfoEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_TELNotifyECallEntryUpdateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELNotifyLineAndRoamingStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_TELNotifySCallEntryInfoEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_TELNotifySCallEntryUpdateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_TELReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_TELRequestConfirmDisconnectProfileEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_TELRequestDiagCommandToTelEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_TELRequestDownloadStopEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELRequestECallEntryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_TELRequestEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_TELRequestGetLineStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELRequestInOutSuspendEndEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELRequestInOutSuspendEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELRequestMBCallMuteResEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_TELRequestSCallEntryInfoEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELRequestStartVCSEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TELResponseConfirmDisconnectProfileEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_TELResponseGetLineStatusEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_TELResponseStartVCSEvent` | event | 9 | 0 | 2 | 6 |

### TELEMATICS

37 classes · 32 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 92 virtual methods · 143 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_TelematicsExtIF::CommandResult`, `IPI_TelematicsExtIF::NotifyCommand`

**Receiver classes:** `IPI_TelematicsReplyEventReceiver`, `IPI_TelematicsRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_TelematicsReplyEventReceiver` (28): `OnIPI_TELEMCommandResultEvent`, `OnIPI_TELEMNotifyCommandConnectWorkshopWlanEvent`, `OnIPI_TELEMNotifyCommandConnectivityStatusEvent`, `OnIPI_TELEMNotifyCommandCurrentDoIPConnectionEvent`, `OnIPI_TELEMNotifyCommandCurrentDoIPStateEvent`, `OnIPI_TELEMNotifyCommandCurrentInternetSourceEvent`, `OnIPI_TELEMNotifyCommandCurrentJ2534SessionEvent`, `OnIPI_TELEMNotifyCommandDownloadStatusEvent`, `OnIPI_TELEMNotifyCommandEvent`, `OnIPI_TELEMNotifyCommandIPactivityEvent`, `OnIPI_TELEMNotifyCommandPSIMConnectionStatusEvent`, `OnIPI_TELEMNotifyCommandPSIMNetworkConfigurationEvent`, `OnIPI_TELEMNotifyCommandPSIMNetworkOperatorCommandEvent`, `OnIPI_TELEMNotifyCommandPSIMPhoneOperationModeEvent`, `OnIPI_TELEMNotifyCommandPSIMRegisterStateEvent`, `OnIPI_TELEMNotifyCommandPSIMSendingDataEvent`, `OnIPI_TELEMNotifyCommandPSIMSignalStrengthEvent`, `OnIPI_TELEMNotifyCommandPSIMStateEvent`, `OnIPI_TELEMNotifyCommandPSIMUssdEvent`, `OnIPI_TELEMNotifyCommandRemoteDiagnosticInfoEvent`, `OnIPI_TELEMNotifyCommandRemoteDiagnosticLinkEvent`, `OnIPI_TELEMNotifyCommandTextFromOperatorToUserEvent`, `OnIPI_TELEMNotifyCommandWLANAPConnDevEvent`, `OnIPI_TELEMNotifyCommandWLANChannelFreqInfoEvent`, `OnIPI_TELEMNotifyCommandWLANModeEvent`, `OnIPI_TELEMNotifyCommandWLANSTAConnectEvent`, `OnIPI_TELEMNotifyCommandWLANSTAStatusEvent`, `OnIPI_TELEMNotifyCommandWorkshopWlanDetectedEvent`
    - `IPI_TelematicsRequestEventReceiver` (2): `OnIPI_TELEMSendCommandEvent`, `OnIPI_TelematicsRequestDiagCommandToTelematicsEvent`

**Reply event classes (1):** `IPI_TelematicsReplyEvent`

**Notify event classes (27):** `IPI_TELEMNotifyCommandConnectWorkshopWlanEvent`, `IPI_TELEMNotifyCommandConnectivityStatusEvent`, `IPI_TELEMNotifyCommandCurrentDoIPConnectionEvent`, `IPI_TELEMNotifyCommandCurrentDoIPStateEvent`, `IPI_TELEMNotifyCommandCurrentInternetSourceEvent`, `IPI_TELEMNotifyCommandCurrentJ2534SessionEvent`, `IPI_TELEMNotifyCommandDownloadStatusEvent`, `IPI_TELEMNotifyCommandEvent`, `IPI_TELEMNotifyCommandIPactivityEvent`, `IPI_TELEMNotifyCommandPSIMConnectionStatusEvent`, `IPI_TELEMNotifyCommandPSIMNetworkConfigurationEvent`, `IPI_TELEMNotifyCommandPSIMNetworkOperatorCommandEvent`, `IPI_TELEMNotifyCommandPSIMPhoneOperationModeEvent`, `IPI_TELEMNotifyCommandPSIMRegisterStateEvent`, `IPI_TELEMNotifyCommandPSIMSendingDataEvent`, `IPI_TELEMNotifyCommandPSIMSignalStrengthEvent`, `IPI_TELEMNotifyCommandPSIMStateEvent`, `IPI_TELEMNotifyCommandPSIMUssdEvent`, `IPI_TELEMNotifyCommandRemoteDiagnosticInfoEvent`, `IPI_TELEMNotifyCommandRemoteDiagnosticLinkEvent`, `IPI_TELEMNotifyCommandTextFromOperatorToUserEvent`, `IPI_TELEMNotifyCommandWLANAPConnDevEvent`, `IPI_TELEMNotifyCommandWLANChannelFreqInfoEvent`, `IPI_TELEMNotifyCommandWLANModeEvent`, `IPI_TELEMNotifyCommandWLANSTAConnectEvent`, `IPI_TELEMNotifyCommandWLANSTAStatusEvent`, `IPI_TELEMNotifyCommandWorkshopWlanDetectedEvent`

???+ info "All 37 classes in TELEMATICS"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Telematics` | service/IF | 4 | 0 | 0 | 3 |
    | `IPI_TelematicsExtIF` | service/IF | 5 | 2 | 0 | 3 |
    | `IPI_TelematicsExtIFMsgParser` | support | 3 | 0 | 0 | 3 |
    | `IPI_TelematicsReplyEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_TelematicsReplyEventReceiver` | receiver | 31 | 0 | 28 | 3 |
    | `IPI_TelematicsRequestDiagCommandToTelematicsEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TelematicsRequestEvent` | event | 5 | 0 | 1 | 4 |
    | `IPI_TelematicsRequestEventReceiver` | receiver | 5 | 0 | 2 | 3 |
    | `IPI_TELEMCommandResultEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandConnectivityStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandConnectWorkshopWlanEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandCurrentDoIPConnectionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandCurrentDoIPStateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandCurrentInternetSourceEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandCurrentJ2534SessionEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandDownloadStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandIPactivityEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMConnectionStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMNetworkConfigurationEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMNetworkOperatorCommandEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMPhoneOperationModeEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMRegisterStateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMSendingDataEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMSignalStrengthEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMStateEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandPSIMUssdEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandRemoteDiagnosticInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandRemoteDiagnosticLinkEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandTextFromOperatorToUserEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandWLANAPConnDevEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandWLANChannelFreqInfoEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandWLANModeEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandWLANSTAConnectEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandWLANSTAStatusEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMNotifyCommandWorkshopWlanDetectedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_TELEMSendCommandEvent` | event | 6 | 0 | 2 | 4 |

### TOM

10 classes · 5 event classes · 1 sender fn · 0 static accessors · 2 receiver classes · 8 virtual methods · 53 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_TOM::GetInputSource`

**Receiver classes:** `IPI_TOMReplyEventReceiver`, `IPI_TOMRequestEventReceiver`

**Reply event classes (1):** `IPI_TOMReplyEvent`

???+ info "All 10 classes in TOM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_TOM` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_TOMExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_TOMExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_TOMGetInputSourceEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TOMReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_TOMReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_TOMRequestEchoCancelerEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TOMRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_TOMRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_TOMRequestMicrophoneMuteEvent` | event | 8 | 0 | 2 | 6 |

### UGW

8 classes · 3 event classes · 0 sender fns · 1 static accessor · 2 receiver classes · 5 virtual methods · 41 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

**Receiver classes:** `IPI_UGWReplyEventReceiver`, `IPI_UGWRequestEventReceiver`

**Reply event classes (1):** `IPI_UGWReplyEvent`

???+ info "All 8 classes in UGW"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_UGW` | service/IF | 4 | 0 | 0 | 3 |
    | `IPI_UGWExtIF` | support | 6 | 0 | 1 | 5 |
    | `IPI_UGWExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_UGWReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_UGWReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_UGWRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_UGWRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_UGWXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### VF

21 classes · 8 event classes · 2 sender fns · 1 static accessor · 2 receiver classes · 31 virtual methods · 90 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_VF::NotifyUserProfileId`, `IPI_VFExtIF::NotifyVCSCallStateEvent`

**Receiver classes:** `IPI_VFReplyEventReceiver`, `IPI_VFRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_VFReplyEventReceiver` (1): `OnIPI_VFReplyBackupRecoveryFinEvent`
    - `IPI_VFRequestEventReceiver` (1): `OnIPI_NotifyUserProfileId`

**Reply event classes (2):** `IPI_VFReplyBackupRecoveryFinEvent`, `IPI_VFReplyEvent`

**Notify event classes (1):** `IPI_VFNotifyVCSCallStateEvent`

???+ info "All 21 classes in VF"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_VF` | service/IF | 5 | 1 | 0 | 3 |
    | `IPI_VF_CountryData` | support | 1 | 0 | 0 | 1 |
    | `IPI_VF_GlobalResetData` | support | 1 | 0 | 0 | 1 |
    | `IPI_VF_ResetTime` | support | 1 | 0 | 0 | 1 |
    | `IPI_VFExternalDestinationsEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_VFExtIF` | service/IF | 7 | 1 | 1 | 5 |
    | `IPI_VFExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_VFNotifyVCSCallStateEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_VFReplyBackupRecoveryFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_VFReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_VFReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_VFRequestBackupRecoveryEventToVFunc` | support | 6 | 0 | 2 | 4 |
    | `IPI_VFRequestCameraViewChangeToVFunc` | support | 6 | 0 | 2 | 4 |
    | `IPI_VFRequestContryCodeChangeToVFunc` | support | 6 | 0 | 2 | 4 |
    | `IPI_VFRequestDiagCommandToVFuncEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_VFRequestDisplayStatusChangeToVFunc` | support | 6 | 0 | 2 | 4 |
    | `IPI_VFRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_VFRequestEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_VFRequestTripComputerDataEventToVFunc` | support | 6 | 0 | 2 | 4 |
    | `IPI_VFRequestYYYYEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_VFXXXXUpdatedEvent` | event | 8 | 0 | 2 | 6 |

### VOICE_VR

19 classes · 7 event classes · 0 sender fns · 0 static accessors · 0 receiver classes · 30 virtual methods · 91 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

???+ info "All 19 classes in VOICE_VR"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_SpeechDataUpdateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_SpeechDBDeleteEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_VoiceMessage` | support | 35 | 0 | 1 | 5 |
    | `IPI_VoiceOutputClient` | support | 8 | 0 | 5 | 3 |
    | `IPI_VoiceRequestData` | support | 14 | 0 | 1 | 5 |
    | `IPI_VoiceTagDeletedEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_VoiceTagGotEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_VoiceTagInfo` | support | 10 | 0 | 1 | 5 |
    | `IPI_VoiceTagRegisteredEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_VRDictionary` | support | 23 | 0 | 0 | 4 |
    | `IPI_VRDictionaryCreatedEvent` | event | 11 | 0 | 2 | 4 |
    | `IPI_VRDictionaryCreateParam` | support | 12 | 0 | 0 | 5 |
    | `IPI_VRGuidanceInfo` | support | 9 | 0 | 1 | 5 |
    | `IPI_VRItemDetail` | support | 9 | 0 | 1 | 5 |
    | `IPI_VRItemDetailGotEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_VRSyncInfo` | support | 11 | 0 | 3 | 5 |
    | `IPI_VRVoiceInfo` | support | 9 | 0 | 1 | 5 |
    | `IPI_VRWordInfo` | support | 6 | 0 | 1 | 5 |
    | `IPI_VRWordItem` | support | 6 | 0 | 1 | 5 |

### WLAN

8 classes · 3 event classes · 0 sender fns · 1 static accessor · 2 receiver classes · 4 virtual methods · 39 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

**Receiver classes:** `IPI_WLANReplyEventReceiver`, `IPI_WLANRequestEventReceiver`

**Reply event classes (1):** `IPI_WLANReplyEvent`

???+ info "All 8 classes in WLAN"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_WLAN` | service/IF | 4 | 0 | 0 | 3 |
    | `IPI_WLANExtIF` | support | 5 | 0 | 0 | 5 |
    | `IPI_WLANExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_WLANReplyEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_WLANReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_WLANRequestDiagCommandToWLANEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_WLANRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_WLANRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### CORE

88 classes · 59 event classes · 38 sender fns · 1 static accessor · 2 receiver classes · 164 virtual methods · 469 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Unknown::AppSettingLibStatus`, `IPI_Unknown::DateTimeFomartUpdate`, `IPI_Unknown::DeleteVoiceTag`, `IPI_Unknown::DisplayModeUpdate`, `IPI_Unknown::GetVRItemDetail`, `IPI_Unknown::GetVoiceTag`, `IPI_Unknown::IXportSettings`, `IPI_Unknown::MediaAccessRestart`, `IPI_Unknown::MediaAccessStop`, `IPI_Unknown::NotifyAntiTheftStateEvent`, `IPI_Unknown::NotifyAudioVolumeAllEvent`, `IPI_Unknown::NotifyAudioVolumeOneEvent`, `IPI_Unknown::NotifyDisplayVolumeEvent`, `IPI_Unknown::NotifyEARACallEvent`, `IPI_Unknown::NotifyFreeRAM`, `IPI_Unknown::NotifyFullFeatureEvent`, `IPI_Unknown::NotifyGestureEvent`, `IPI_Unknown::NotifyIPLMStatusEvent`, `IPI_Unknown::NotifyModeStatusEvent`, `IPI_Unknown::NotifyOperationRestrictionEvent`, `IPI_Unknown::NotifyRestartMemoryResource`, `IPI_Unknown::NotifyTelematicsCommand`, `IPI_Unknown::NotifyUGMStatusEvent`, `IPI_Unknown::NotifyUserProfileFinEvent`, `IPI_Unknown::NotifyVRDictionaryCreated`, `IPI_UnknownExtIF::NotifyAppActivateFinEvent`, `IPI_UnknownExtIF::NotifyCommandResult`, `IPI_UnknownExtIF::NotifyDataResetFinEvent`, `IPI_UnknownExtIF::NotifyIXportSettingsFin`, `IPI_UnknownExtIF::NotifyLanguageChanged`, `IPI_UnknownExtIF::NotifyMediaAccessStopReady`, `IPI_UnknownExtIF::NotifyProcSharedArrayUpdated`, `IPI_UnknownExtIF::NotifyShutdownReady`, `IPI_UnknownExtIF::NotifyStopProcessingFinEvent`, `IPI_UnknownExtIF::NotifyVRItemDetailGot`, `IPI_UnknownExtIF::NotifyVoiceTagDeleted`, `IPI_UnknownExtIF::NotifyVoiceTagGot`, `IPI_UnknownExtIF::NotifyVoiceTagRegistered`

**Receiver classes:** `IPI_UnknownReplyEventReceiver`, `IPI_UnknownRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_UnknownReplyEventReceiver` (6): `OnIPI_ReplyAppActivateFinEvent`, `OnIPI_ReplyDataResetFinEvent`, `OnIPI_ReplyStopProcessingFinEvent`, `OnIPI_ReplyTelematicsCommandResultEvent`, `OnIPI_ResponseReleaseMemoryResourceEvent`, `OnIPI_VoiceTagDeletedEvent`
    - `IPI_UnknownRequestEventReceiver` (21): `OnIPI_DeleteVoiceTagEvent`, `OnIPI_NotifyAudioVolumeAllEvent`, `OnIPI_NotifyAudioVolumeOneEvent`, `OnIPI_NotifyDisplayVolumeEvent`, `OnIPI_NotifyEARACallEvent`, `OnIPI_NotifyFreeRAMEvent`, `OnIPI_NotifyFullFeatureEvent`, `OnIPI_NotifyGestureEvent`, `OnIPI_NotifyIPLMStatusEvent`, `OnIPI_NotifyRestartMemoryResourceEvent`, `OnIPI_NotifyTelematicsCommandEvent`, `OnIPI_NotifyUGMStatusEvent`, `OnIPI_NotifyUserProfileFinEvent`, `OnIPI_RequestAppActivateEvent`, `OnIPI_RequestDataBackupEvent`, `OnIPI_RequestDataResetEvent`, `OnIPI_RequestReleaseMemoryResourceEvent`, `OnIPI_RequestStopProcessingEvent`, `OnIPI_RequestTelematicsCommandEvent`, `OnIPI_UserProfilePrepareEvent`, `OnIPI_VRDictionaryCreatedEvent`

**Reply event classes (5):** `IPI_ReplyAppActivateFinEvent`, `IPI_ReplyDataResetFinEvent`, `IPI_ReplyStopProcessingFinEvent`, `IPI_ReplyTelematicsCommandResultEvent`, `IPI_UnknownReplyEvent`

**Notify event classes (19):** `IPI_NotifyAntiTheftStateEvent`, `IPI_NotifyAppSettingLibStatusEvent`, `IPI_NotifyAudioVolumeAllEvent`, `IPI_NotifyAudioVolumeOneEvent`, `IPI_NotifyDisplayVolumeEvent`, `IPI_NotifyEARACallEvent`, `IPI_NotifyFreeRAMEvent`, `IPI_NotifyFullFeatureEvent`, `IPI_NotifyGestureEvent`, `IPI_NotifyIPLMStatusEvent`, `IPI_NotifyLanguageChangedEvent`, `IPI_NotifyModeStatusEvent`, `IPI_NotifyOperationRestrictionEvent`, `IPI_NotifyRestartMemoryResourceEvent`, `IPI_NotifyTelematicsCommandEvent`, `IPI_NotifyUGMStatusEvent`, `IPI_NotifyUserProfileFinEvent`, `IPI_RegisterADBNotifyListEvent`, `IPI_UnRegisterADBNotifyListEvent`

???+ info "All 88 classes in CORE"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Base` | support | 4 | 0 | 1 | 3 |
    | `IPI_Core` | support | 9 | 0 | 0 | 3 |
    | `IPI_DeleteVoiceTagEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_DownloadCompStatusEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_Element` | support | 5 | 0 | 0 | 5 |
    | `IPI_ElementObjList` | support | 8 | 0 | 0 | 5 |
    | `IPI_EnableAPIX2LogChangedEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_Event` | event | 8 | 0 | 2 | 6 |
    | `IPI_ExternalInterface` | support | 12 | 0 | 2 | 4 |
    | `IPI_ExtIFBase` | support | 5 | 0 | 0 | 5 |
    | `IPI_ExtIFMsgParser` | support | 8 | 0 | 2 | 5 |
    | `IPI_GetVoiceTagEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_GetVRItemDetailEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_IXportSettingsEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_IXportSettingsFinEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_LocDiagInfo` | support | 13 | 0 | 1 | 5 |
    | `IPI_LogFile` | support | 4 | 0 | 0 | 3 |
    | `IPI_LonLat` | support | 6 | 0 | 1 | 5 |
    | `IPI_MediaAccessRestartEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_MediaAccessStopEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_MediaAccessStopReadyEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NotifyAntiTheftStateEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NotifyAppSettingLibStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_NotifyAudioVolumeAllEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_NotifyAudioVolumeOneEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NotifyDisplayVolumeEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_NotifyEARACallEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NotifyFreeRAMEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NotifyFullFeatureEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NotifyGestureEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_NotifyIPLMStatusEvent` | event | 10 | 0 | 2 | 6 |
    | `IPI_NotifyLanguageChangedEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_NotifyModeStatusEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NotifyOperationRestrictionEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_NotifyRestartMemoryResourceEvent` | event | 13 | 0 | 2 | 6 |
    | `IPI_NotifyTelematicsCommandEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_NotifyUGMStatusEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_NotifyUserProfileFinEvent` | event | 6 | 0 | 2 | 4 |
    | `IPI_NotifyUserProfileId` | support | 6 | 0 | 2 | 4 |
    | `IPI_Object` | support | 5 | 0 | 0 | 5 |
    | `IPI_Phoneme` | support | 8 | 0 | 1 | 5 |
    | `IPI_PointInfo` | support | 24 | 0 | 1 | 5 |
    | `IPI_ProcObserver` | support | 8 | 0 | 0 | 4 |
    | `IPI_ProcObserverObjList` | support | 10 | 0 | 0 | 5 |
    | `IPI_ProcObserverObjListEx` | support | 4 | 0 | 0 | 3 |
    | `IPI_ProcObserverObjListIterator` | support | 6 | 0 | 0 | 6 |
    | `IPI_ProcSharedArrayUpdatedEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ProcSharedMemory` | support | 10 | 0 | 0 | 2 |
    | `IPI_ProcSharedMemoryList` | support | 12 | 0 | 0 | 5 |
    | `IPI_ProcSharedMemoryListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_RegisterADBDataStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_RegisterADBNotifyListEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_RegisterVoiceTagEvent` | event | 9 | 0 | 2 | 4 |
    | `IPI_RegPointTelData` | support | 6 | 0 | 1 | 5 |
    | `IPI_ReplyAppActivateFinEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ReplyDataResetFinEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ReplyStopProcessingFinEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ReplyTelematicsCommandResultEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ReqStartRestartEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_RequestAppActivateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_RequestDataBackupEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_RequestDataResetEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_RequestHiPriorityFileDeleteEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_RequestLanguageChangeEvent` | event | 7 | 0 | 2 | 4 |
    | `IPI_RequestReleaseMemoryResourceEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_RequestStopProcessingEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_RequestTelematicsCommandEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ResponseHiPriorityFileDeleteEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_ResponseReleaseMemoryResourceEvent` | event | 12 | 0 | 2 | 6 |
    | `IPI_SendCommandEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_ShutdownEvent` | event | 9 | 0 | 3 | 6 |
    | `IPI_ShutdownReadyEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_SsDisplayModeUpdateEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_TadDateTimeFomartUpdateEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_TadTimeInfoUpdateEvent` | event | 11 | 0 | 2 | 6 |
    | `IPI_TPVoiceRequestData` | support | 7 | 0 | 1 | 5 |
    | `IPI_Unknown` | service/IF | 30 | 25 | 0 | 4 |
    | `IPI_UnknownExtIF` | service/IF | 18 | 13 | 0 | 5 |
    | `IPI_UnknownExtIFMsgParser` | support | 5 | 0 | 0 | 5 |
    | `IPI_UnknownReplyEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_UnknownReplyEventReceiver` | receiver | 11 | 0 | 6 | 5 |
    | `IPI_UnknownRequestEvent` | event | 7 | 0 | 1 | 6 |
    | `IPI_UnknownRequestEventReceiver` | receiver | 26 | 0 | 21 | 5 |
    | `IPI_UnRegisterADBDataStatusEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_UnRegisterADBNotifyListEvent` | event | 8 | 0 | 2 | 6 |
    | `IPI_UserProfilePrepareEvent` | event | 8 | 0 | 2 | 4 |
    | `IPI_VCSStatusUpdateEvent` | event | 9 | 0 | 2 | 6 |
    | `IPI_VICSHistory` | support | 9 | 0 | 1 | 5 |

## Appendix

**App-name registry** (`IPI_APLNAME_*` data exports — the module's own domain catalog): `ADB`, `AMM`, `ANDROIDAUTO`, `AV`, `AVPLAYER`, `BROWSER`, `BT`, `BTAPLAYER`, `CAMERA`, `COM`, `COMMUNICATION`, `DFT`, `DIAG`, `DIM`, `DIPO`, `DLNA`, `DOCVIEW`, `DTS`, `DTV`, `FILE_CLEANER`, `FIM`, `HMI`, `ICD`, `IPODPLAYER`, `MAPUPDATE`, `MIRRORLINK`, `MISC`, `MSG`, `NAVI`, `OTAM`, `PLAYER`, `QTARBITER`, `RADIO`, `RESOURCE_MANAGER`, `TEL`, `TELEMATICS`, `TOM`, `UGW`, `VF`, `WLAN`

**Unparsed export names:** none.

Raw mangled names are intentionally omitted everywhere a readable `Class::Method` name exists ([Legal & Ethics](../legal.md)).
