# IPI event catalog

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/ipicatalog.py <path-to-IPILib.dll>` (`generated 2026-12-31T03:55:50Z`).

Evidence base: RAMIMAGE/modules/IPILib.dll (IHU 3.2), static export analysis — see [Methodology](../methodology.md).

`IPILib.dll` is the IHU's inter-process event bus: every app talks over **IPI events**. This catalog reconstructs the bus surface from the module's export table — MSVC-mangled C++ names rendered as `Class::Method`; no disassembly is involved.

**How to read it** (from the mangling): *sender (static) functions* (`Class@@SA…`) are the "post this event" APIs, e.g. `IPI_Navi::NotifyLowFuel`; `OnIPI_…` virtuals are the handler slots declared on `*EventReceiver` classes; ctor/dtor/vftable exports (`??…`) are counted per class but not listed by name. Domains follow the module's own app registry (`IPI_APLNAME_*` data exports — 40 names), plus `DATASERVER`, `VOICE_VR` and a `CORE` catch-all for bus plumbing and unscoped events.

Parse stats: `IPILib.dll` export slots — `11280` named (all parsed), `0` ordinal-only, mapped to `1028` classes.

## Summary

| Domain | Classes | Event classes | Sender (static) fns | Receiver classes |
|---|---:|---:|---:|---:|
| [ADB](#adb) | 43 | 34 | 51 | 2 |
| [AMM](#amm) | 11 | 6 | 6 | 2 |
| [ANDROIDAUTO](#androidauto) | 15 | 10 | 8 | 2 |
| [AV](#av) | 13 | 7 | 10 | 2 |
| [BROWSER](#browser) | 18 | 12 | 11 | 2 |
| [BT](#bt) | 54 | 41 | 55 | 2 |
| [CAMERA](#camera) | 9 | 4 | 4 | 2 |
| [COM](#com) | 69 | 54 | 0 | 0 |
| [COMMUNICATION](#communication) | 15 | 5 | 71 | 4 |
| [DATASERVER](#dataserver) | 23 | 18 | 13 | 2 |
| [DFT](#dft) | 11 | 6 | 6 | 2 |
| [DIAG](#diag) | 53 | 48 | 50 | 2 |
| [DIM](#dim) | 10 | 5 | 6 | 2 |
| [DIPO](#dipo) | 11 | 6 | 4 | 2 |
| [DLNA](#dlna) | 11 | 6 | 6 | 2 |
| [DOCVIEW](#docview) | 9 | 4 | 4 | 2 |
| [DTV](#dtv) | 8 | 3 | 1 | 2 |
| [FILE_CLEANER](#file_cleaner) | 9 | 4 | 5 | 2 |
| [FIM](#fim) | 15 | 10 | 8 | 2 |
| [HMI](#hmi) | 122 | 108 | 115 | 2 |
| [ICD](#icd) | 9 | 4 | 4 | 2 |
| [MAPUPDATE](#mapupdate) | 31 | 25 | 28 | 2 |
| [MIRRORLINK](#mirrorlink) | 24 | 19 | 16 | 2 |
| [MISC](#misc) | 13 | 8 | 6 | 2 |
| [MSG](#msg) | 21 | 16 | 15 | 2 |
| [NAVI](#navi) | 81 | 67 | 81 | 2 |
| [OTA](#ota) | 20 | 15 | 13 | 2 |
| [PLAYER](#player) | 13 | 8 | 8 | 2 |
| [QTARBITER](#qtarbiter) | 28 | 23 | 21 | 2 |
| [RADIO](#radio) | 17 | 11 | 10 | 2 |
| [RESOURCE](#resource) | 15 | 10 | 8 | 2 |
| [TEL](#tel) | 36 | 28 | 50 | 2 |
| [TELEMATICS](#telematics) | 37 | 32 | 83 | 2 |
| [TOM](#tom) | 10 | 5 | 5 | 2 |
| [UGW](#ugw) | 8 | 3 | 0 | 2 |
| [VF](#vf) | 21 | 8 | 15 | 2 |
| [VOICE_VR](#voice_vr) | 19 | 7 | 0 | 0 |
| [WLAN](#wlan) | 8 | 3 | 3 | 2 |
| [CORE](#core) | 88 | 59 | 54 | 2 |
| **Total** | **1028** | **742** | **854** | **76** |

## Domains

### ADB

43 classes · 34 event classes · 51 sender fns · 1 static accessor · 2 receiver classes · 162 virtual methods · 241 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_ADB::ADBInvalidStatusReply`, `IPI_ADB::DataChangedStatus`, `IPI_ADB::DownloadCompStatus`, `IPI_ADB::DownloadUnCompStatus`, `IPI_ADB::GetDownloadModeList`, `IPI_ADB::RegisterADBDataStatusList`, `IPI_ADB::RegisterADBNotifyList`, `IPI_ADB::RegisterPBAPConnect`, `IPI_ADB::RequestAddressBookImport`, `IPI_ADB::RequestAddressBookImportCancel`, `IPI_ADB::RequestConfirmDisconnectProfile`, `IPI_ADB::RequestEntryInfo`, `IPI_ADB::RequestEntryNo`, `IPI_ADB::RequestGetEntry`, `IPI_ADB::RequestNR`, `IPI_ADB::RequestSCallEntry`, `IPI_ADB::RequestSCallEntry_ECall`, `IPI_ADB::RequestSaveNaviContainer`, `IPI_ADB::RequestStringSearch`, `IPI_ADB::RequestvCardStop`, `IPI_ADB::SetDownloadModeList`, `IPI_ADB::SpeechDataUpdateStatus`, `IPI_ADB::UnDataChangedStatus`, `IPI_ADB::UnRegisterADBDataStatusList`, `IPI_ADB::UnRegisterADBNotifyList`, `IPI_ADB::UnRegisterPBAPConnect`, `IPI_ADB::UnSpeechDataUpdateStatus`, `IPI_ADB::UnvCardStop`, `IPI_ADB::VCardStop`, `IPI_ADBExtIF::ADBReplyNREvent`, `IPI_ADBExtIF::ADBReplyStringSearchEvent`, `IPI_ADBExtIF::NotifyADBCreateBegin`, `IPI_ADBExtIF::NotifyADBDataChanged`, `IPI_ADBExtIF::NotifyADBInvalidStatus`, `IPI_ADBExtIF::NotifyDataChanged`, `IPI_ADBExtIF::NotifyDataReady`, `IPI_ADBExtIF::NotifyDownloadComp`, `IPI_ADBExtIF::NotifyDownloadCompForTEL`, `IPI_ADBExtIF::NotifyGetEntryInfoEvent`, `IPI_ADBExtIF::NotifyPBAPConnectForRetry`, `IPI_ADBExtIF::NotifyReplyConfirmDisconnectProfileEvent`, `IPI_ADBExtIF::NotifyReplyGetDownloadListEvent`, `IPI_ADBExtIF::NotifyReplySetDownloadListEvent`, `IPI_ADBExtIF::NotifyRequestEntryInfoEvent`, `IPI_ADBExtIF::NotifyRequestEntryNoEvent`, `IPI_ADBExtIF::NotifySCallEntryEvent`, `IPI_ADBExtIF::NotifySCallEntry_ECallEvent`, `IPI_ADBExtIF::NotifySaveNavigationContainerFinEvent`, `IPI_ADBExtIF::NotifySpeechDBDelete`, `IPI_ADBExtIF::NotifySpeechDataUpdate`, `IPI_ADBExtIF::NotifyVCardStopEvent`

**Receiver classes:** `IPI_ADBReplyEventReceiver`, `IPI_ADBRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_ADBReplyEventReceiver` (22): `OnADBReplyNREvent`, `OnADBReplySCallEntryEvent`, `OnADBReplySCallEntry_ECallEvent`, `OnADBReplyvCardStopEvent`, `OnIPI_ADBCreateBeginEvent`, `OnIPI_ADBInvalidStatusEvent`, `OnIPI_ADBReplyConfirmDisconnectProfileEvent`, `OnIPI_ADBReplyEntryInfoEvent`, `OnIPI_ADBReplyEntryNoEvent`, `OnIPI_ADBReplyGetDLModeListEvent`, `OnIPI_ADBReplySetDLModeListEvent`, `OnIPI_ADBReplyStringSearchEvent`, `OnIPI_ADBResponseGetEntryEvent`, `OnIPI_ADBSaveNaviContainerFinEvent`, `OnIPI_ADB_DataChangedStatusEvent`, `OnIPI_ADB_TELDownloadCompStatusEvent`, `OnIPI_ADB_TELNotifyPBAPConnectEvent`, `OnIPI_DataChangedStatusEvent`, `OnIPI_DataReadyStatusEvent`, `OnIPI_DownloadCompStatusEvent`, `OnIPI_SpeechDBDeleteEvent`, `OnIPI_SpeechDataUpdateEvent`
    - `IPI_ADBRequestEventReceiver` (3): `OnIPI_ADBGetDownloadModeListEvent`, `OnIPI_ADBRequestConfirmDisconnectProfileEvent`, `OnIPI_ADBSetDownloadModeListEvent`

**Reply event classes (12):** `IPI_ADBInvalidStatusReplyEvent`, `IPI_ADBReplyConfirmDisconnectProfileEvent`, `IPI_ADBReplyEntryInfoEvent`, `IPI_ADBReplyEntryNoEvent`, `IPI_ADBReplyEvent`, `IPI_ADBReplyGetDLModeListEvent`, `IPI_ADBReplyNREvent`, `IPI_ADBReplySCallEntryEvent`, `IPI_ADBReplySCallEntry_ECallEvent`, `IPI_ADBReplySetDownloadModeListEvent`, `IPI_ADBReplyStringSearchEvent`, `IPI_ADBReplyVCardStopEvent`

**Notify event classes (1):** `IPI_ADB_TELNotifyPBAPConnectEvent`

???+ info "All 43 classes in ADB"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_ADB` | service/IF | 36 | 29 | 0 | 3 |
    | `IPI_ADB_DataChangedStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADB_EntryInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_ADB_RequestAddressBookImportCancelEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ADB_RequestAddressBookImportEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADB_TELDownloadCompStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADB_TELNotifyPBAPConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBCreateBeginEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBDownloadModeInfo` | support | 12 | 0 | 3 | 5 |
    | `IPI_ADBDownloadModeInfoObjList` | support | 17 | 0 | 0 | 5 |
    | `IPI_ADBDownloadModeInfoObjListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_ADBExtIF` | service/IF | 28 | 22 | 0 | 5 |
    | `IPI_ADBExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_ADBGetDownloadModeListEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ADBInvalidStatusEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ADBInvalidStatusReplyEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBReplyConfirmDisconnectProfileEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_ADBReplyEntryInfoEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_ADBReplyEntryNoEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_ADBReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_ADBReplyEventReceiver` | receiver | 27 | 0 | 22 | 5 |
    | `IPI_ADBReplyGetDLModeListEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_ADBReplyNREvent` | event | 17 | 0 | 4 | 6 |
    | `IPI_ADBReplySCallEntry_ECallEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBReplySCallEntryEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBReplySetDownloadModeListEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_ADBReplyStringSearchEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_ADBReplyVCardStopEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBRequestConfirmDisconnectProfileEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ADBRequestEntryInfoEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ADBRequestEntryNoEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_ADBRequestEventReceiver` | receiver | 8 | 0 | 3 | 5 |
    | `IPI_ADBRequestGetEntryEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ADBRequestNREvent` | event | 17 | 0 | 4 | 4 |
    | `IPI_ADBRequestSaveNaviContainerEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_ADBRequestSCallEntry_ECallEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ADBRequestSCallEntryEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ADBRequestStringSearchEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ADBRequestvCardEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ADBResponseGetEntryEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ADBSaveNaviContainerFinEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_ADBSetDownloadModeListEvent` | event | 14 | 0 | 4 | 6 |

### AMM

11 classes · 6 event classes · 6 sender fns · 0 static accessors · 2 receiver classes · 22 virtual methods · 59 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_AMM::ChangeAudioSource`, `IPI_AMM::NotifyStartEndAudioSource`, `IPI_AMM::RequestInfoSourceChange`, `IPI_AMM::RequestTACancel`, `IPI_AMM::SubscribeXXXX`, `IPI_AMM::UnsubscribeXXXX`

**Receiver classes:** `IPI_AMMReplyEventReceiver`, `IPI_AMMRequestEventReceiver`

**Reply event classes (1):** `IPI_AMMReplyEvent`

**Notify event classes (1):** `IPI_AMMNotifyStartEndAudioSourceEvent`

???+ info "All 11 classes in AMM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_AMM` | service/IF | 13 | 6 | 0 | 3 |
    | `IPI_AMMChangeAudioSourceEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_AMMExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_AMMExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_AMMNotifyStartEndAudioSourceEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_AMMReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_AMMReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AMMRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_AMMRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AMMRequestInfoSourceChangeEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_AMMRequestTACancelEvent` | event | 10 | 0 | 4 | 6 |

### ANDROIDAUTO

15 classes · 10 event classes · 8 sender fns · 1 static accessor · 2 receiver classes · 35 virtual methods · 81 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_AndroidAuto::InformationSourceChange`, `IPI_AndroidAuto::NotifyBTAuthData`, `IPI_AndroidAuto::NotifyBTPairingComp`, `IPI_AndroidAuto::NotifyBluetoothPairingReady`, `IPI_AndroidAuto::NotifyConnectUnknownDevice`, `IPI_AndroidAuto::NotifyTouchEvent`, `IPI_AndroidAuto::RequestDiagCommandToAndroidAuto`, `IPI_AndroidAuto::RequestStartAndroidAutoAuthentication`

**Receiver classes:** `IPI_AndroidAutoReplyEventReceiver`, `IPI_AndroidAutoRequestEventReceiver`

**Reply event classes (1):** `IPI_AndroidAutoReplyEvent`

**Notify event classes (5):** `IPI_AndroidAutoNotifyBTAuthDataEvent`, `IPI_AndroidAutoNotifyBTPairingCompEvent`, `IPI_AndroidAutoNotifyBluetoothPairingReadyEvent`, `IPI_AndroidAutoNotifyConnectUnknownDeviceEvent`, `IPI_AndroidAutoNotifyTouchEvent`

???+ info "All 15 classes in ANDROIDAUTO"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_AndroidAuto` | service/IF | 15 | 8 | 0 | 3 |
    | `IPI_AndroidAutoExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_AndroidAutoExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_AndroidAutoInformationSourceChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_AndroidAutoNotifyBluetoothPairingReadyEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_AndroidAutoNotifyBTAuthDataEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_AndroidAutoNotifyBTPairingCompEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_AndroidAutoNotifyConnectUnknownDeviceEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_AndroidAutoNotifyTouchEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_AndroidAutoReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_AndroidAutoReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AndroidAutoRequestDiagCommandToAndroidAutoEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_AndroidAutoRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_AndroidAutoRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AndroidAutoRequestStartAndroidAutoAuthenticationEvent` | event | 12 | 0 | 4 | 6 |

### AV

13 classes · 7 event classes · 10 sender fns · 1 static accessor · 2 receiver classes · 26 virtual methods · 70 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_AV::NotifyStationInfo`, `IPI_AV::RequestDiagCommandToPlayer`, `IPI_AV::RequestStopStreaming`, `IPI_AV::SubscribeAudioSourceStatus`, `IPI_AV::SubscribeStreamingStatus`, `IPI_AV::UnsubscribeAudioSourceStatus`, `IPI_AV::UnsubscribeStreamingStatus`, `IPI_AVExtIF::NotifyAudioSourceStatus`, `IPI_AVExtIF::NotifyStopStreaming`, `IPI_AVExtIF::NotifyStreamingStatus`

**Receiver classes:** `IPI_AVReplyEventReceiver`, `IPI_AVRequestEventReceiver`

**Reply event classes (1):** `IPI_AVReplyEvent`

???+ info "All 13 classes in AV"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_AV` | service/IF | 14 | 7 | 0 | 3 |
    | `IPI_AVAudioSourceStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_AVExtIF` | service/IF | 9 | 3 | 0 | 5 |
    | `IPI_AVExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_AVReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_AVReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AVRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_AVRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_AVRequestStopStreamingEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_AVResponseStopStreamingEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_AVStationInfo` | support | 15 | 0 | 3 | 5 |
    | `IPI_AVStationInfoEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_AVStreamingStatusEvent` | event | 13 | 0 | 4 | 6 |

### BROWSER

18 classes · 12 event classes · 11 sender fns · 1 static accessor · 2 receiver classes · 48 virtual methods · 95 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Browser::AbortProcessingOnlineUserData`, `IPI_Browser::NotifyBrowsingEndPermission`, `IPI_Browser::NotifyFinishingImportOnlineUserData`, `IPI_Browser::ReplyCheckedPhoneNumber`, `IPI_Browser::ReplyDiagOwnersManualPartNumber`, `IPI_Browser::ReplyImportedAddressBook`, `IPI_Browser::RequestBrowserEndBlockOwnersManual`, `IPI_Browser::RequestBrowserStartBlockOwnersManual`, `IPI_Browser::RequestDiagCommandToBrowser`, `IPI_Browser::RequestRequiredExchangeData`, `IPI_BrowserExtIF::ReplyRequiredExchangeData`

**Receiver classes:** `IPI_BrowserReplyEventReceiver`, `IPI_BrowserRequestEventReceiver`

**Reply event classes (5):** `IPI_BrowserExchangeDataReplyEvent`, `IPI_BrowserReplyCheckedPhoneNumberEvent`, `IPI_BrowserReplyDiagOwnersManualPartNumberEvent`, `IPI_BrowserReplyEvent`, `IPI_BrowserReplyImportedAddressBookEvent`

**Notify event classes (2):** `IPI_BrowserNotifyBrowsingEndPermissionEvent`, `IPI_BrowserNotifyFinishingImportEvent`

???+ info "All 18 classes in BROWSER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Browser` | service/IF | 17 | 10 | 0 | 3 |
    | `IPI_BrowserAbortProcessingOUDEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_BrowserExchangeDataEvent` | event | 17 | 0 | 4 | 6 |
    | `IPI_BrowserExchangeDataReplyEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_BrowserExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_BrowserExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_BrowserNotifyBrowsingEndPermissionEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BrowserNotifyFinishingImportEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_BrowserReplyCheckedPhoneNumberEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BrowserReplyDiagOwnersManualPartNumberEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BrowserReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_BrowserReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_BrowserReplyImportedAddressBookEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BrowserRequestDiagCommandToBrowserEvent` | event | 11 | 0 | 5 | 4 |
    | `IPI_BrowserRequestEndBlockOwnersManualEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BrowserRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_BrowserRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_BrowserRequestStartBlockOwnersManualEnvet` | support | 10 | 0 | 4 | 6 |

### BT

54 classes · 41 event classes · 55 sender fns · 1 static accessor · 2 receiver classes · 181 virtual methods · 294 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_BT::NotifyAAPStatus`, `IPI_BT::RequestAvoidInterference`, `IPI_BT::RequestBluetoothPairing`, `IPI_BT::RequestCancelDataProfileConnect`, `IPI_BT::RequestDataProfileConnect`, `IPI_BT::RequestDataProfileDisconnect`, `IPI_BT::RequestDeleteCallList`, `IPI_BT::RequestDiagCommandToBT`, `IPI_BT::RequestGetBluetoothInfo`, `IPI_BT::RequestGetMAPMASStatus`, `IPI_BT::RequestMAPMASConnect`, `IPI_BT::RequestMAPMASDisconnect`, `IPI_BT::RequestOPPConnect`, `IPI_BT::RequestPBAPConnect`, `IPI_BT::RequestPBAPDisconnect`, `IPI_BT::RequestPluggingDeviceAVPDisonnect`, `IPI_BT::RequestTalkingModeChange`, `IPI_BT::SubscribeConnectDeviceStatus`, `IPI_BT::SubscribeDataCommInfo`, `IPI_BT::SubscribeDeviceListStatus`, `IPI_BT::SubscribeDiscconnectInvalidAVP`, `IPI_BT::SubscribeLastAudioDeviceInfo`, `IPI_BT::SubscribeMAPMASStatus`, `IPI_BT::SubscribeProhibitMAPMASConnect`, `IPI_BT::SubscribeSCOConnectStatus`, `IPI_BT::UnsubscribeConnectDeviceStatus`, `IPI_BT::UnsubscribeDataCommInfo`, `IPI_BT::UnsubscribeDeviceListStatus`, `IPI_BT::UnsubscribeDiscconnectInvalidAVP`, `IPI_BT::UnsubscribeLastAudioDeviceInfo`, `IPI_BT::UnsubscribeMAPMASStatus`, `IPI_BT::UnsubscribeProhibitMAPMASConnect`, `IPI_BT::UnsubscribeSCOConnectStatus`, `IPI_BTExtIF::NotifyConnectDeviceStatus`, `IPI_BTExtIF::NotifyDataCommInfo`, `IPI_BTExtIF::NotifyDeviceListStatus`, `IPI_BTExtIF::NotifyDisconnectInvalidAVP`, `IPI_BTExtIF::NotifyLastAudioDeviceInfo`, `IPI_BTExtIF::NotifyMAPMASStatus`, `IPI_BTExtIF::NotifyOPPConnectStatus`, `IPI_BTExtIF::NotifyProhibitMAPMASConnect`, `IPI_BTExtIF::NotifyResponseAvoidInterference`, `IPI_BTExtIF::NotifyResponseDataProfileConnect`, `IPI_BTExtIF::NotifyResponseDataProfileDisconnect`, `IPI_BTExtIF::NotifyResponseDeleteCallList`, `IPI_BTExtIF::NotifyResponseGetBluetoothInfo`, `IPI_BTExtIF::NotifyResponseGetMAPMASStatus`, `IPI_BTExtIF::NotifyResponseMAPMASConnect`, `IPI_BTExtIF::NotifyResponseMAPMASDisconnect`, `IPI_BTExtIF::NotifyResponseOPPConnect`, `IPI_BTExtIF::NotifyResponsePBAPConnect`, `IPI_BTExtIF::NotifyResponsePBAPDisconnect`, `IPI_BTExtIF::NotifyResponsePluggingDeviceAVPDisonnect`, `IPI_BTExtIF::NotifyResponseTalkingModeChange`, `IPI_BTExtIF::NotifySCOConnectStatus`

**Receiver classes:** `IPI_BTReplyEventReceiver`, `IPI_BTRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_BTReplyEventReceiver` (8): `OnIPI_BTDisconnectInvalidAVPEvent`, `OnIPI_BTLastAudioDeviceInfoEvent`, `OnIPI_BTResponseAvoidInterferenceEvent`, `OnIPI_BTResponseMAPMASDisconnectEvent`, `OnIPI_BTResponsePBAPConnectEvent`, `OnIPI_BTResponsePBAPDisconnectEvent`, `OnIPI_BTResponsePluggingDeviceAVPDisonnectEvent`, `OnIPI_BTResponseTalkingModeChangeEvent`
    - `IPI_BTRequestEventReceiver` (8): `OnIPI_BTAAPStatusNotificationEvent`, `OnIPI_BTRequestAvoidInterferenceEvent`, `OnIPI_BTRequestBlutoothPairingEvent`, `OnIPI_BTRequestMAPMASDisconnectEvent`, `OnIPI_BTRequestPBAPConnectEvent`, `OnIPI_BTRequestPBAPDisconnectEvent`, `OnIPI_BTRequestPluggingDeviceAVPDisonnectEvent`, `OnIPI_BTRequestTalkingModeChangeEvent`

**Reply event classes (1):** `IPI_BTReplyEvent`

???+ info "All 54 classes in BT"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_BT` | service/IF | 40 | 33 | 0 | 3 |
    | `IPI_BTAAPStatusNotificationEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTAuthDevInfo` | support | 17 | 0 | 3 | 5 |
    | `IPI_BTAuthDevInfoObjList` | support | 17 | 0 | 0 | 5 |
    | `IPI_BTAuthDevInfoObjListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_BTChannelInfo` | support | 1 | 0 | 0 | 1 |
    | `IPI_BTConnectDeviceInfo` | support | 42 | 0 | 3 | 5 |
    | `IPI_BTConnectDeviceStatusEvent` | event | 31 | 0 | 4 | 6 |
    | `IPI_BTDataCommInfoEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_BTDeviceListStatusEvent` | event | 17 | 0 | 4 | 6 |
    | `IPI_BTDisconnectInvalidAVPEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTExtIF` | service/IF | 26 | 22 | 0 | 3 |
    | `IPI_BTExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_BTLastAudioDeviceInfoEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTMAPMASDevInfo` | support | 1 | 0 | 0 | 1 |
    | `IPI_BTMAPMASInfo` | support | 4 | 0 | 0 | 4 |
    | `IPI_BTMAPMASStatusEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_BTOPPConnectStatusEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_BTProfileInfo` | support | 1 | 0 | 0 | 1 |
    | `IPI_BTProhibitMAPMASConnectEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_BTReplyEventReceiver` | receiver | 13 | 0 | 8 | 5 |
    | `IPI_BTRequestAvoidInterferenceEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTRequestBluetoothPairingEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTRequestCancelDataProfileConnectEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BTRequestDataProfileConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTRequestDataProfileDisconnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTRequestDeleteCallListEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BTRequestDiagCommandToBTEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_BTRequestEventReceiver` | receiver | 13 | 0 | 8 | 5 |
    | `IPI_BTRequestGetBluetoothInfoEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BTRequestGetMAPMASStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTRequestMAPMASConnectEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTRequestMAPMASDisconnectEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTRequestOPPConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTRequestPBAPConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTRequestPBAPDisconnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTRequestPluggingDeviceAVPDisonnectEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_BTRequestTalkingModeChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTResponseAvoidInterferenceEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponseDataProfileConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponseDataProfileDisconnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponseDeleteCallListEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponseGetBluetoothInfoEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_BTResponseGetMAPMASStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTResponseMAPMASConnectEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_BTResponseMAPMASDisconnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponseOPPConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponsePBAPConnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponsePBAPDisconnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponsePluggingDeviceAVPDisonnectEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTResponseTalkingModeChangeEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_BTSCOConnectStatusEvent` | event | 19 | 0 | 4 | 6 |

### CAMERA

9 classes · 4 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 11 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Camera::RequestYYYY`, `IPI_Camera::SubscribeXXXX`, `IPI_Camera::UnsubscribeXXXX`, `IPI_CameraExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_CameraReplyEventReceiver`, `IPI_CameraRequestEventReceiver`

**Reply event classes (1):** `IPI_CameraReplyEvent`

???+ info "All 9 classes in CAMERA"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Camera` | service/IF | 10 | 3 | 0 | 3 |
    | `IPI_CameraExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_CameraExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_CameraReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_CameraReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_CameraRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_CameraRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_CameraRequestYYYYEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_CameraXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### COM

69 classes · 54 event classes · 0 sender fns · 0 static accessors · 0 receiver classes · 260 virtual methods · 288 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

???+ info "All 69 classes in COM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_COM_ADP_STAT` | support | 1 | 0 | 0 | 1 |
    | `IPI_COMAddRoutingEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMChangeIapInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMChangeIapPrioritiesEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMChangeSelectIapEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMConnectInternetEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMConnectInternetPreCheckedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMConnectionInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_COMConnectionInfoGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMDataCommStoppedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMDataCommunicationInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMDataDeviceInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMDeleteRoutingEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMDisconnectInternetEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetConnectionInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetGpcsCountryListEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetGpcsProviderInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetGpcsProviderListEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetGpcsProviderSubsetListEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetIapInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetIapListEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetRemoteDevAdpNameEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGetSelectIapEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGpcsCountry` | support | 9 | 0 | 3 | 5 |
    | `IPI_COMGpcsCountryList` | support | 12 | 0 | 3 | 5 |
    | `IPI_COMGpcsCountryListGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGpcsProvider` | support | 9 | 0 | 3 | 5 |
    | `IPI_COMGpcsProviderInfoGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGpcsProviderList` | support | 12 | 0 | 3 | 5 |
    | `IPI_COMGpcsProviderListGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMGpcsProviderSubset` | support | 9 | 0 | 3 | 5 |
    | `IPI_COMGpcsProviderSubsetList` | support | 12 | 0 | 3 | 5 |
    | `IPI_COMGpcsProviderSubsetListGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMIap` | support | 9 | 0 | 3 | 5 |
    | `IPI_COMIapInfo` | support | 9 | 0 | 3 | 5 |
    | `IPI_COMIapInfoChangedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMIapInfoGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMIapList` | support | 12 | 0 | 3 | 5 |
    | `IPI_COMIapListGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMIapPrioritiesChangedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMInternetConnectedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMInternetConnectStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMInternetDisconnectedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMInternetServiceStartedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMInternetServiceStoppedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMIPNetworkStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMIPNetworkStatusInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_CommandResultEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_COMPreCheckConnectInternetEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMProviderInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_COMRemoteDevAdpNameGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMRequestDiagCommandToCommEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMRequestNetworkStatusToCommEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMRoutingAddedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMRoutingDeletedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMRoutingInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_COMSelectIapChangedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMSelectIapGotEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMServiceSetUpEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMSetupEventService` | support | 9 | 0 | 4 | 4 |
    | `IPI_COMStartInternetServiceEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMStartupFinEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMStopDataCommEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMStopInternetServiceEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMSubscribeDataCommunicationInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMUnsubscribeDataCommunicationInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMUpdateCertificateEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMUpdateIapEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_COMUpdateSelectIapEvent` | event | 9 | 0 | 4 | 4 |

### COMMUNICATION

15 classes · 5 event classes · 71 sender fns · 2 static accessors · 4 receiver classes · 22 virtual methods · 64 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Communication::SubscribeETCGuidanceSetting`, `IPI_Communication::UnsubscribeETCGuidanceSetting`, `IPI_CommunicationExtIF::NotifyETCGuidanceSetting`, `IPI_Communicator::AddRouting`, `IPI_Communicator::ChangeIapInfo`, `IPI_Communicator::ChangeSelectIap`, `IPI_Communicator::ConnectInternet`, `IPI_Communicator::DeleteRouting`, `IPI_Communicator::DisconnectInternet`, `IPI_Communicator::GetConnectionInfo`, `IPI_Communicator::GetGpcsCountryList`, `IPI_Communicator::GetGpcsProviderInfo`, `IPI_Communicator::GetGpcsProviderList`, `IPI_Communicator::GetGpcsProviderSubsetList`, `IPI_Communicator::GetIapInfo`, `IPI_Communicator::GetIapList`, `IPI_Communicator::GetRemoteDevAdpName`, `IPI_Communicator::GetSelectIap`, `IPI_Communicator::PreCheckConnectInternet`, `IPI_Communicator::RequestDiagCommandToComm`, `IPI_Communicator::RequestNetworkStatusToComm`, `IPI_Communicator::SetUpService`, `IPI_Communicator::StartInternetService`, `IPI_Communicator::StopDataComm`, `IPI_Communicator::StopInternetService`, `IPI_Communicator::SubscribeDataCommunicationInfo`, `IPI_Communicator::SubscribeDataDeviceInfo`, `IPI_Communicator::SubscribeIPNetworkStatus`, `IPI_Communicator::SubscribeInternetConnectStatus`, `IPI_Communicator::SubscribeStartupFin`, `IPI_Communicator::SubscribeUpdateCertificate`, `IPI_Communicator::SubscribeUpdateIap`, `IPI_Communicator::SubscribeUpdateSelectIap`, `IPI_Communicator::UnsubscribeDataCommunicationInfo`, `IPI_Communicator::UnsubscribeDataDeviceInfo`, `IPI_Communicator::UnsubscribeIPNetworkStatus`, `IPI_Communicator::UnsubscribeInternetConnectStatus`, `IPI_Communicator::UnsubscribeStartupFin`, `IPI_Communicator::UnsubscribeUpdateCertificate`, `IPI_Communicator::UnsubscribeUpdateIap`, `IPI_Communicator::UnsubscribeUpdateSelectIap`, `IPI_Communicator::UpdateIapPriorities`, `IPI_CommunicatorExtIF::NotifyConnectInternetPreChecked`, `IPI_CommunicatorExtIF::NotifyConnectionInfoGot`, `IPI_CommunicatorExtIF::NotifyDataCommStopped`, `IPI_CommunicatorExtIF::NotifyDataCommunicationInfo`, `IPI_CommunicatorExtIF::NotifyDataDeviceInfo`, `IPI_CommunicatorExtIF::NotifyGpcsCountryListGot`, `IPI_CommunicatorExtIF::NotifyGpcsProviderInfoGot`, `IPI_CommunicatorExtIF::NotifyGpcsProviderListGot`, `IPI_CommunicatorExtIF::NotifyGpcsProviderSubsetListGot`, `IPI_CommunicatorExtIF::NotifyIPNetworkStatus`, `IPI_CommunicatorExtIF::NotifyIapInfoChanged`, `IPI_CommunicatorExtIF::NotifyIapInfoGot`, `IPI_CommunicatorExtIF::NotifyIapListGot`, `IPI_CommunicatorExtIF::NotifyIapPrioritiesChanged`, `IPI_CommunicatorExtIF::NotifyInternetConnectStatus`, `IPI_CommunicatorExtIF::NotifyInternetConnected`, `IPI_CommunicatorExtIF::NotifyInternetDisconnected`, `IPI_CommunicatorExtIF::NotifyInternetServiceStarted`, `IPI_CommunicatorExtIF::NotifyInternetServiceStopped`, `IPI_CommunicatorExtIF::NotifyRemoteDevAdpNameGot`, `IPI_CommunicatorExtIF::NotifyRoutingAdded`, `IPI_CommunicatorExtIF::NotifyRoutingDeleted`, `IPI_CommunicatorExtIF::NotifySelectIapChanged`, `IPI_CommunicatorExtIF::NotifySelectIapGot`, `IPI_CommunicatorExtIF::NotifyServiceSetup`, `IPI_CommunicatorExtIF::NotifyStartupFin`, `IPI_CommunicatorExtIF::NotifyUpdateCertificate`, `IPI_CommunicatorExtIF::NotifyUpdateIap`, `IPI_CommunicatorExtIF::NotifyUpdateSelectIap`

**Receiver classes:** `IPI_CommunicationReplyEventReceiver`, `IPI_CommunicationRequestEventReceiver`, `IPI_CommunicatorReplyEventReceiver`, `IPI_CommunicatorRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_CommunicatorReplyEventReceiver` (5): `OnIPI_COMIPNetworkStatusEvent`, `OnIPI_COMInternetServiceStartedEvent`, `OnIPI_COMInternetServiceStoppedEvent`, `OnIPI_COMRemoteDevAdpNameGotEvent`, `OnIPI_COMServiceSetUpEvent`
    - `IPI_CommunicatorRequestEventReceiver` (5): `OnIPI_COMGetRemoteDevAdpNameEvent`, `OnIPI_COMRequestNetworkStatusToCommEvent`, `OnIPI_COMSetUpServiceEvent`, `OnIPI_COMStartInternetServiceEvent`, `OnIPI_COMStopInternetServiceEvent`

**Reply event classes (2):** `IPI_CommunicationReplyEvent`, `IPI_CommunicatorReplyEvent`

**Notify event classes (1):** `IPI_CommunicationNotifyETCGuidanceSettingEvent`

???+ info "All 15 classes in COMMUNICATION"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Communication` | service/IF | 9 | 2 | 0 | 3 |
    | `IPI_CommunicationExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_CommunicationExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_CommunicationNotifyETCGuidanceSettingEvent` | event | 12 | 0 | 6 | 6 |
    | `IPI_CommunicationReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_CommunicationReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_CommunicationRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_CommunicationRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_Communicator` | service/IF | 46 | 39 | 0 | 3 |
    | `IPI_CommunicatorExtIF` | service/IF | 33 | 29 | 0 | 3 |
    | `IPI_CommunicatorExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_CommunicatorReplyEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_CommunicatorReplyEventReceiver` | receiver | 8 | 0 | 5 | 3 |
    | `IPI_CommunicatorRequestEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_CommunicatorRequestEventReceiver` | receiver | 8 | 0 | 5 | 3 |

### DATASERVER

23 classes · 18 event classes · 13 sender fns · 1 static accessor · 2 receiver classes · 69 virtual methods · 128 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DataServer::FinExDeviceDataResetEvent`, `IPI_DataServer::NotifyImportExportExecDeter`, `IPI_DataServer::NotifyImportExportStart`, `IPI_DataServer::NotifyNaviCommand`, `IPI_DataServer::NotifyOnlineUserDataImport`, `IPI_DataServer::NotifyReadyImport`, `IPI_DataServer::RequestInstallPermissionMapUpdate`, `IPI_DataServer::RequestInstallPermissionOTAManager`, `IPI_DataServer::SendNaviCommand`, `IPI_DataServer::SubscribeDeviceData`, `IPI_DataServer::UnsubscribeDeviceData`, `IPI_DataServerExtIF::ReplyInstallPermissionMapUpdate`, `IPI_DataServerExtIF::ReplyInstallPermissionOTAManager`

**Receiver classes:** `IPI_DataServerReplyEventReceiver`, `IPI_DataServerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_DataServerReplyEventReceiver` (2): `OnIPI_DataServerReplyInstallPermissionMapUpdateEvent`, `OnIPI_DataServerReplyInstallPermissionOTAManagerEvent`

**Reply event classes (3):** `IPI_DataServerReplyEvent`, `IPI_DataServerReplyInstallPermissionMapUpdateEvent`, `IPI_DataServerReplyInstallPermissionOTAManagerEvent`

**Notify event classes (2):** `IPI_DataServerNotifyNaviCommandEvent`, `IPI_DataServerNotifyReadyImportEvent`

???+ info "All 23 classes in DATASERVER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DataChangedStatusEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_DataReadyStatusEvent` | event | 20 | 0 | 4 | 6 |
    | `IPI_DataServer` | service/IF | 18 | 11 | 0 | 3 |
    | `IPI_DataServerConfirmDeviceDataEvent` | event | 12 | 0 | 5 | 7 |
    | `IPI_DataServerExtIF` | service/IF | 9 | 2 | 0 | 5 |
    | `IPI_DataServerExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DataServerFinExDeviceDataResetEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DataServerImportExportExecDeterEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DataServerImportExportStartEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DataServerNaviCommandEvent` | event | 11 | 0 | 4 | 7 |
    | `IPI_DataServerNaviCommandResultEvent` | event | 12 | 0 | 5 | 7 |
    | `IPI_DataServerNotifyNaviCommandEvent` | event | 8 | 0 | 1 | 7 |
    | `IPI_DataServerNotifyReadyImportEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_DataServerOnlineUserDataImportEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DataServerReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DataServerReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_DataServerReplyInstallPermissionMapUpdateEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DataServerReplyInstallPermissionOTAManagerEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DataServerRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DataServerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DataServerRequestInstallPermissionMapUpdateEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DataServerRequestInstallPermissionOTAManagerEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DataServerSendNaviCommandEvent` | event | 8 | 0 | 1 | 7 |

### DFT

11 classes · 6 event classes · 6 sender fns · 1 static accessor · 2 receiver classes · 22 virtual methods · 59 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DfT::NotifyDiagOperateEvent`, `IPI_DfT::NotifyRotaryInfoEvent`, `IPI_DfT::NotifyUGWOperateEvent`, `IPI_DfT::SubscribeXXXX`, `IPI_DfT::UnsubscribeXXXX`, `IPI_DfTExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_DfTReplyEventReceiver`, `IPI_DfTRequestEventReceiver`

**Reply event classes (1):** `IPI_DfTReplyEvent`

**Notify event classes (3):** `IPI_DfTNotifyDiagOperateEvent`, `IPI_DfTNotifyRotaryInfoEvent`, `IPI_DfTNotifyUGWOperateEvent`

???+ info "All 11 classes in DFT"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DfT` | service/IF | 12 | 5 | 0 | 3 |
    | `IPI_DfTExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_DfTExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DfTNotifyDiagOperateEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DfTNotifyRotaryInfoEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DfTNotifyUGWOperateEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_DfTReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DfTReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DfTRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DfTRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DfTXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### DIAG

53 classes · 48 event classes · 50 sender fns · 1 static accessor · 2 receiver classes · 201 virtual methods · 207 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Diag::DtcClear`, `IPI_Diag::FinChangeCIEvent`, `IPI_Diag::FinChangeSystemParameterEvent`, `IPI_Diag::FinChangeUserDataEvent`, `IPI_Diag::FinExDeviceDataResetEvent`, `IPI_Diag::GetDiagOwnersManualPartNumber`, `IPI_Diag::GetScreenShotLogFIM`, `IPI_Diag::GetSoftWareVersionFIM`, `IPI_Diag::InputSourceRes`, `IPI_Diag::NotifyInfoSourceChange`, `IPI_Diag::NotifyInstall`, `IPI_Diag::NotifyInstallCancel`, `IPI_Diag::NotifyLoadingMediaInfo`, `IPI_Diag::OutputSerialLogSetting`, `IPI_Diag::ReplyDiagCommandFromAndroidAuto`, `IPI_Diag::ReplyDiagCommandFromBT`, `IPI_Diag::ReplyDiagCommandFromBrowser`, `IPI_Diag::ReplyDiagCommandFromComm`, `IPI_Diag::ReplyDiagCommandFromDIM`, `IPI_Diag::ReplyDiagCommandFromDLNA`, `IPI_Diag::ReplyDiagCommandFromDiPO`, `IPI_Diag::ReplyDiagCommandFromHmi`, `IPI_Diag::ReplyDiagCommandFromMapUpdate`, `IPI_Diag::ReplyDiagCommandFromMsg`, `IPI_Diag::ReplyDiagCommandFromNavi`, `IPI_Diag::ReplyDiagCommandFromPlayer`, `IPI_Diag::ReplyDiagCommandFromTel`, `IPI_Diag::ReplyDiagCommandFromTelematics`, `IPI_Diag::ReplyDiagCommandFromTuner`, `IPI_Diag::ReplyDiagCommandFromVFunc`, `IPI_Diag::ReplyDiagCommandFromWLAN`, `IPI_Diag::ReplyNetworkStatusFromComm`, `IPI_Diag::ReplyStartSensorRecordEvent`, `IPI_Diag::ReplyStopSensorRecordEvent`, `IPI_Diag::ReplySwdlEndBlockOwnersManual`, `IPI_Diag::ReplySwdlStartBlockOwnersManual`, `IPI_Diag::RequestChangeSide`, `IPI_Diag::RequestUds`, `IPI_Diag::SerialLogCheck`, `IPI_Diag::ServiceHistoryReadIHUFIM`, `IPI_Diag::ServiceHistoryWriteIHUFIM`, `IPI_Diag::SubscribeNotifyResponseUds`, `IPI_Diag::SubscribeXXXX`, `IPI_Diag::UnsubscribeNotifyResponseUds`, `IPI_Diag::UnsubscribeXXXX`, `IPI_Diag::UsbCheck`, `IPI_Diag::WriteScreenShotLogFIM`, `IPI_DiagExtIF::NotifyDiagXXXXUpdated`, `IPI_DiagExtIF::NotifyResponseUds`, `IPI_DiagExtIF::ReplyChangeSide`

**Receiver classes:** `IPI_DiagReplyEventReceiver`, `IPI_DiagRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_DiagReplyEventReceiver` (12): `OnIPI_DiagReplyChangeSideEvent`, `OnIPI_DiagReplyDiagCommandFromAndroidAutoEvent`, `OnIPI_DiagReplyDiagCommandFromDIMEvent`, `OnIPI_DiagReplyDiagCommandFromDiPOEvent`, `OnIPI_DiagReplyDiagCommandFromMsgEvent`, `OnIPI_DiagReplyDiagCommandFromWLANEvent`, `OnIPI_DiagReplyNetworkStatusFromCommEvent`, `OnIPI_DiagReplyStartSensorRecordEvent`, `OnIPI_DiagReplyStopSensorRecordEvent`, `OnIPI_DiagReplySwdlEndBlockOwnersManualEvent`, `OnIPI_DiagReplySwdlStartBlockOwnersManualEvent`, `OnIPI_DiagResponseUdsEvent`

**Reply event classes (24):** `IPI_DiagReplyChangeSideEvent`, `IPI_DiagReplyDiagCommandFromAndroidAutoEvent`, `IPI_DiagReplyDiagCommandFromBTEvent`, `IPI_DiagReplyDiagCommandFromBrowserEvent`, `IPI_DiagReplyDiagCommandFromCommEvent`, `IPI_DiagReplyDiagCommandFromDIMEvent`, `IPI_DiagReplyDiagCommandFromDLNAEvent`, `IPI_DiagReplyDiagCommandFromDiPOEvent`, `IPI_DiagReplyDiagCommandFromHmiEvent`, `IPI_DiagReplyDiagCommandFromMapUpdateEvent`, `IPI_DiagReplyDiagCommandFromMsgEvent`, `IPI_DiagReplyDiagCommandFromNaviEvent`, `IPI_DiagReplyDiagCommandFromPlayerEvent`, `IPI_DiagReplyDiagCommandFromTelEvent`, `IPI_DiagReplyDiagCommandFromTelematicsEvent`, `IPI_DiagReplyDiagCommandFromTunerEvent`, `IPI_DiagReplyDiagCommandFromVFuncEvent`, `IPI_DiagReplyDiagCommandFromWLANEvent`, `IPI_DiagReplyEvent`, `IPI_DiagReplyNetworkStatusFromCommEvent`, `IPI_DiagReplyStartSensorRecordEvent`, `IPI_DiagReplyStopSensorRecordEvent`, `IPI_DiagReplySwdlEndBlockOwnersManualEvent`, `IPI_DiagReplySwdlStartBlockOwnersManualEvent`

**Notify event classes (3):** `IPI_DiagNotifyInfoSourceChangeEvent`, `IPI_DiagNotifyInstallCancelEvent`, `IPI_DiagNotifyInstallEvent`

???+ info "All 53 classes in DIAG"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Diag` | service/IF | 54 | 47 | 0 | 3 |
    | `IPI_DiagDtcClearEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagExtIF` | service/IF | 7 | 3 | 0 | 3 |
    | `IPI_DiagExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_DiagFinChangeCIEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagFinChangeSystemParameterEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagFinChangeUserDataEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagFinExDeviceDataResetEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagGetDiagOwnersManualPartNumberEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagGetScreenShotLogEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagGetSoftWareVersionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagInputSourceResEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagLoadingMediaInfoEvent` | event | 13 | 0 | 4 | 4 |
    | `IPI_DiagNotifyInfoSourceChangeEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagNotifyInstallCancelEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagNotifyInstallEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagOutputSerialLogSettingEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagReplyChangeSideEvent` | event | 10 | 0 | 6 | 4 |
    | `IPI_DiagReplyDiagCommandFromAndroidAutoEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromBrowserEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromBTEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromCommEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromDIMEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromDiPOEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromDLNAEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromHmiEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromMapUpdateEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromMsgEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromNaviEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromPlayerEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromTelematicsEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromTelEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromTunerEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromVFuncEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyDiagCommandFromWLANEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagReplyEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_DiagReplyEventReceiver` | receiver | 15 | 0 | 12 | 3 |
    | `IPI_DiagReplyNetworkStatusFromCommEvent` | event | 14 | 0 | 4 | 4 |
    | `IPI_DiagReplyStartSensorRecordEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagReplyStopSensorRecordEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagReplySwdlEndBlockOwnersManualEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagReplySwdlStartBlockOwnersManualEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DiagRequestChangeSideEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagRequestEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_DiagRequestEventReceiver` | receiver | 3 | 0 | 0 | 3 |
    | `IPI_DiagResponseUdsEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagSerialLogCheckEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagServiceHistoryReadIHUEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagServiceHistoryWriteIHUEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagUdsEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DiagUsbCheckEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_DiagWriteScreenShotLogEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_DiagXXXXUpdatedEvent` | event | 9 | 0 | 4 | 4 |

### DIM

10 classes · 5 event classes · 6 sender fns · 1 static accessor · 2 receiver classes · 15 virtual methods · 53 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DIM::OnIPI_EnableAPIX2LogChangedEvent`, `IPI_DIM::RequestDiagCommandToDIM`, `IPI_DIM::RequestYYYY`, `IPI_DIM::SubscribeXXXX`, `IPI_DIM::UnsubscribeXXXX`, `IPI_DIMExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_DIMReplyEventReceiver`, `IPI_DIMRequestEventReceiver`

**Reply event classes (1):** `IPI_DIMReplyEvent`

???+ info "All 10 classes in DIM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DIM` | service/IF | 12 | 5 | 0 | 3 |
    | `IPI_DIMExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_DIMExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DIMReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DIMReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DIMRequestDiagCommandToDIMEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_DIMRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DIMRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DIMRequestYYYYEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_DIMXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### DIPO

11 classes · 6 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 19 virtual methods · 57 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DiPO::InformationSourceChange`, `IPI_DiPO::NotifyConnectCarPlayPreferredDevice`, `IPI_DiPO::NotifyTouchEvent`, `IPI_DiPO::RequestDiagCommandToDiPO`

**Receiver classes:** `IPI_DiPOReplyEventReceiver`, `IPI_DiPORequestEventReceiver`

**Reply event classes (1):** `IPI_DiPOReplyEvent`

**Notify event classes (2):** `IPI_DiPONotifyConnectCarPlayPreferredDeviceEvent`, `IPI_DiPONotifyTouchEvent`

???+ info "All 11 classes in DIPO"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DiPO` | service/IF | 11 | 4 | 0 | 3 |
    | `IPI_DiPOExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_DiPOExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DiPOInformationSourceChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_DiPONotifyConnectCarPlayPreferredDeviceEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_DiPONotifyTouchEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_DiPOReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DiPOReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DiPORequestDiagCommandToDiPOEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_DiPORequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DiPORequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### DLNA

11 classes · 6 event classes · 6 sender fns · 1 static accessor · 2 receiver classes · 20 virtual methods · 55 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DLNA::NotifyIpaddrDisabled`, `IPI_DLNA::NotifyIpaddrEnabled`, `IPI_DLNA::RequestDiagCommandToDLNAEvent`, `IPI_DLNA::RequestGetTpegUrl`, `IPI_DLNA::SubscribeXXXX`, `IPI_DLNA::UnsubscribeXXXX`

**Receiver classes:** `IPI_DLNAReplyEventReceiver`, `IPI_DLNARequestEventReceiver`

**Reply event classes (1):** `IPI_DLNAReplyEvent`

**Notify event classes (2):** `IPI_DLNANotifyIpaddrDisabledEvent`, `IPI_DLNANotifyIpaddrEnabledEvent`

???+ info "All 11 classes in DLNA"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DLNA` | service/IF | 13 | 6 | 0 | 3 |
    | `IPI_DLNAExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_DLNAExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DLNANotifyIpaddrDisabledEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_DLNANotifyIpaddrEnabledEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_DLNAReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DLNAReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DLNARequestDiagCommandToDLNAEvent` | event | 11 | 0 | 5 | 4 |
    | `IPI_DLNARequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DLNARequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DLNARequestGetTpegUrlEvent` | event | 8 | 0 | 4 | 4 |

### DOCVIEW

9 classes · 4 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 12 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DocViewer::NotifyDownloadFin`, `IPI_DocViewer::SubscribeDocViewInfo`, `IPI_DocViewer::UnSubscribeDocViewInfo`, `IPI_DocViewerExtIF::DVNotifyDocViewInfo`

**Receiver classes:** `IPI_DocViewerReplyEventReceiver`, `IPI_DocViewerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_DocViewerReplyEventReceiver` (1): `OnIPI_DVNotifyDocViewInfo`

**Reply event classes (1):** `IPI_DocViewerReplyEvent`

**Notify event classes (2):** `IPI_DVNotifyDocViewInfoEvent`, `IPI_DVNotifyDownloadFinEvent`

???+ info "All 9 classes in DOCVIEW"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DocViewer` | service/IF | 10 | 3 | 0 | 3 |
    | `IPI_DocViewerExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_DocViewerExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DocViewerReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DocViewerReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_DocViewerRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DocViewerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DVNotifyDocViewInfoEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_DVNotifyDownloadFinEvent` | event | 12 | 0 | 4 | 6 |

### DTV

8 classes · 3 event classes · 1 sender fn · 1 static accessor · 2 receiver classes · 7 virtual methods · 39 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_DTV::NotifyTPEGStatus`

**Receiver classes:** `IPI_DTVReplyEventReceiver`, `IPI_DTVRequestEventReceiver`

**Reply event classes (1):** `IPI_DTVReplyEvent`

**Notify event classes (1):** `IPI_DTVNotifyTPEGStatusEvent`

???+ info "All 8 classes in DTV"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_DTV` | service/IF | 8 | 1 | 0 | 3 |
    | `IPI_DTVExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_DTVExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_DTVNotifyTPEGStatusEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_DTVReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DTVReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_DTVRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_DTVRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### FILE_CLEANER

9 classes · 4 event classes · 5 sender fns · 1 static accessor · 2 receiver classes · 11 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_FileCleaner::NotifyFileCleanerRun`, `IPI_FileCleaner::NotifyFileCleanerStop`, `IPI_FileCleaner::RequestHiPriorityFileDelete`, `IPI_FileCleaner::ResponseHiPriorityFileDelete`, `IPI_FileCleanerExtIF::ResponseHiPriorityFileDelete`

**Receiver classes:** `IPI_FileCleanerReplyEventReceiver`, `IPI_FileCleanerRequestEventReceiver`

**Reply event classes (1):** `IPI_FileCleanerReplyEvent`

**Notify event classes (2):** `IPI_FileCleanerNotifyRunEvent`, `IPI_FileCleanerNotifyStopEvent`

???+ info "All 9 classes in FILE_CLEANER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_FileCleaner` | service/IF | 11 | 4 | 0 | 3 |
    | `IPI_FileCleanerExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_FileCleanerExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_FileCleanerNotifyRunEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_FileCleanerNotifyStopEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_FileCleanerReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_FileCleanerReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_FileCleanerRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_FileCleanerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### FIM

15 classes · 10 event classes · 8 sender fns · 1 static accessor · 2 receiver classes · 35 virtual methods · 55 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_FIM::NotifyInitializeBackup`, `IPI_FIM::NotifyInitializeBackup2`, `IPI_FIM::setAllMapVersion`, `IPI_FIM::setFIMCameraChgResult`, `IPI_FIM::setFIMCmdResult`, `IPI_FIM::setHURecIndicator`, `IPI_FIM::setSerialLogSetting`, `IPI_FIM::setSwVersion`

**Receiver classes:** `IPI_FIMReplyEventReceiver`, `IPI_FIMRequestEventReceiver`

**Reply event classes (1):** `IPI_FIMReplyEvent`

**Notify event classes (2):** `IPI_FIMNotifyInitializeBackup2Event`, `IPI_FIMNotifyInitializeBackupEvent`

???+ info "All 15 classes in FIM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_FIM` | service/IF | 15 | 8 | 0 | 3 |
    | `IPI_FIMExtIF` | support | 4 | 0 | 0 | 3 |
    | `IPI_FIMExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_FIMNotifyInitializeBackup2Event` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMNotifyInitializeBackupEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMReplyEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_FIMReplyEventReceiver` | receiver | 3 | 0 | 0 | 3 |
    | `IPI_FIMRequestEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_FIMRequestEventReceiver` | receiver | 3 | 0 | 0 | 3 |
    | `IPI_FIMsetAllMapVersionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMsetFIMCameraChgResultEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMsetFIMCmdResultEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMsetHURecIndicatorEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMsetSerialLogSettingEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_FIMsetSwVersionEvent` | event | 9 | 0 | 4 | 4 |

### HMI

122 classes · 108 event classes · 115 sender fns · 1 static accessor · 2 receiver classes · 620 virtual methods · 489 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_HMIExtIF::NotifyCdcDeviceStatusEvent`, `IPI_HMIExtIF::NotifyIPodDeviceStatusEvent`, `IPI_HMIExtIF::NotifyMtpDeviceStatusEvent`, `IPI_HMIExtIF::NotifySdNaviStatusEvent`, `IPI_HMIExtIF::NotifySdStorageStatusEvent`, `IPI_HMIExtIF::NotifyUsbStorageStatusEvent`, `IPI_HMIExtIF::NotifyUsbStorageStatusEvent2`, `IPI_HMIExtIF::ReplyAndroidDeviceInfoEvent`, `IPI_HMIExtIF::ReplyAndroidDeviceInfoUpdateEvent`, `IPI_HMIExtIF::ReplyCdcDeviceStatusEvent`, `IPI_HMIExtIF::ReplyConfirmQtAppSettingsFileEvent`, `IPI_HMIExtIF::ReplyEntryDeviceCountEvent`, `IPI_HMIExtIF::ReplyEntryDeviceInfoEvent`, `IPI_HMIExtIF::ReplyIOSDeviceInfoEvent`, `IPI_HMIExtIF::ReplyIPodDeviceStatusEvent`, `IPI_HMIExtIF::ReplyInstallCheck`, `IPI_HMIExtIF::ReplyMtpDeviceStatusEvent`, `IPI_HMIExtIF::ReplyQtApplicationUpdatePrepareEvent`, `IPI_HMIExtIF::ReplyReStartReadSpeech`, `IPI_HMIExtIF::ReplySdNaviStatusEvent`, `IPI_HMIExtIF::ReplySdStorageStatusEvent`, `IPI_HMIExtIF::ReplyStartUpdateSpeech`, `IPI_HMIExtIF::ReplyStopReadSpeech`, `IPI_HMIExtIF::ReplyTTSStartUpdateSpeech`, `IPI_HMIExtIF::ReplyUsbStorageStatusEvent`, `IPI_HMIExtIF::ReplyUsbStorageStatusEvent2`, `IPI_HMIManager::Beep`, `IPI_HMIManager::CancelTPVoiceOutput`, `IPI_HMIManager::CancelVoiceOutput`, `IPI_HMIManager::ChangeVoiceOutputMute`, `IPI_HMIManager::DisplayModeUpdate`, `IPI_HMIManager::EchoCancelerRes`, `IPI_HMIManager::GetSoundInStatus`, `IPI_HMIManager::GetSoundOutStatus`, `IPI_HMIManager::GetSoundOutStatusWithMute`, `IPI_HMIManager::GetSpeechInfo`, `IPI_HMIManager::IncomingCall`, `IPI_HMIManager::InformationSourceChange`, `IPI_HMIManager::InformationSourceChangeRes`, `IPI_HMIManager::MBCallMuteRequest`, `IPI_HMIManager::MICMuteChangeRes`, `IPI_HMIManager::NotifyASRDictionarySaved`, `IPI_HMIManager::NotifyAndroidDeviceInfoUpdateEvent`, `IPI_HMIManager::NotifyAppPaneLiveIconUpdateEvent`, `IPI_HMIManager::NotifyAppStateChange`, `IPI_HMIManager::NotifyApplicationStateEvent`, `IPI_HMIManager::NotifyBackUPDataFin`, `IPI_HMIManager::NotifyChangeCIEvent`, `IPI_HMIManager::NotifyChangeParameterEvent`, `IPI_HMIManager::NotifyDeactivateNaviFinEvent`, `IPI_HMIManager::NotifyEWOccur`, `IPI_HMIManager::NotifyIOSDeviceInfoUpdateEvent`, `IPI_HMIManager::NotifyImportEndEvent`, `IPI_HMIManager::NotifyImportStartEvent`, `IPI_HMIManager::NotifyInOutSuspend`, `IPI_HMIManager::NotifyInOutSuspendEnd`, `IPI_HMIManager::NotifyInfoSourceChange`, `IPI_HMIManager::NotifyIniFin`, `IPI_HMIManager::NotifyKeyLockEvent`, `IPI_HMIManager::NotifyMSFilesUpdated`, `IPI_HMIManager::NotifyQtApplicationAbnormalEndEvent`, `IPI_HMIManager::NotifyRmtCtlEvent`, `IPI_HMIManager::NotifyRotaryCtlEvent`, `IPI_HMIManager::NotifySoundMixSetting`, `IPI_HMIManager::NotifySpeechInfoGot`, `IPI_HMIManager::NotifyStartUpdateSpeechEvent`, `IPI_HMIManager::NotifyStopUpdateSpeechEvent`, `IPI_HMIManager::NotifyTTSStartUpdateSpeechEvent`, `IPI_HMIManager::NotifyUserProfileReadyEvent`, `IPI_HMIManager::NotifyUserProfileSetFinEvent`, `IPI_HMIManager::NotifyVRDictionaryUpdate`, `IPI_HMIManager::NotifyVRSyncInfo`, `IPI_HMIManager::OutPutConfirmationRequest`, `IPI_HMIManager::PrepVoiceOutput`, `IPI_HMIManager::RepFinishRestartEvent`, `IPI_HMIManager::RequestAllEntryDeviceInfoEvent`, `IPI_HMIManager::RequestAndroidDeviceInfoEvent`, `IPI_HMIManager::RequestConfirmQtAppSettingsFileEvent`, `IPI_HMIManager::RequestDataResetStartEvent`, `IPI_HMIManager::RequestDiagCommandToHmi`, `IPI_HMIManager::RequestGetAudioVolume`, `IPI_HMIManager::RequestGetAudioVolumeAll`, `IPI_HMIManager::RequestIOSDeviceInfoEvent`, `IPI_HMIManager::RequestIPActivityChangeEvent`, `IPI_HMIManager::RequestInfoSrcProhibit`, `IPI_HMIManager::RequestInfoSrcProhibitCancel`, `IPI_HMIManager::RequestInstallCheck`, `IPI_HMIManager::RequestModeStatusEvent`, `IPI_HMIManager::RequestQtAppRestartEvent`, `IPI_HMIManager::RequestQtApplicationInfoUpdateEvent`, `IPI_HMIManager::RequestQtApplicationUpdatePrepareEvent`, `IPI_HMIManager::RequestReStartReadSpeech`, `IPI_HMIManager::RequestSetAudioVolume`, `IPI_HMIManager::RequestStartUpCarPlayEvent`, `IPI_HMIManager::RequestStopReadSpeech`, `IPI_HMIManager::RequestTPVoiceOutput`, `IPI_HMIManager::RequestVoiceOutput`, `IPI_HMIManager::SaveASRDictionary`, `IPI_HMIManager::SendCommand`, `IPI_HMIManager::StartCameraSwitchingTime`, `IPI_HMIManager::SubscribeNotifyCdcDeviceEvent`, `IPI_HMIManager::SubscribeNotifyIPodDeviceEvent`, `IPI_HMIManager::SubscribeNotifyMtpDeviceEvent`, `IPI_HMIManager::SubscribeNotifySdNaviEvent`, `IPI_HMIManager::SubscribeNotifySdStorageEvent`, `IPI_HMIManager::SubscribeNotifyUsbStorageEvent`, `IPI_HMIManager::SubscribeNotifyUsbStorageEvent2`, `IPI_HMIManager::UnSubscribeNotifyCdcDeviceEvent`, `IPI_HMIManager::UnSubscribeNotifyIPodDeviceEvent`, `IPI_HMIManager::UnSubscribeNotifyMtpDeviceEvent`, `IPI_HMIManager::UnSubscribeNotifySdNaviEvent`, `IPI_HMIManager::UnSubscribeNotifySdStorageEvent`, `IPI_HMIManager::UnSubscribeNotifyUsbStorageEvent`, `IPI_HMIManager::UnSubscribeNotifyUsbStorageEvent2`, `IPI_HMIManager::UserProfileChangeEvent`

**Receiver classes:** `IPI_HMIReplyEventReceiver`, `IPI_HMIRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_HMIReplyEventReceiver` (20): `OnIPI_HMINotifyCdcDeviceStatusEvent`, `OnIPI_HMINotifySdNaviStatusEvent`, `OnIPI_HMINotifyUsbStorageStatusEvent2`, `OnIPI_HMIReplyAndroidDeviceInfoEvent`, `OnIPI_HMIReplyAndroidDeviceInfoUpdateEvent`, `OnIPI_HMIReplyCdcDeviceStatusEvent`, `OnIPI_HMIReplyConfirmQtAppSettingsFileEvent`, `OnIPI_HMIReplyEntryDeviceCountEvent`, `OnIPI_HMIReplyEntryDeviceInfoEvent`, `OnIPI_HMIReplyIOSDeviceInfoEvent`, `OnIPI_HMIReplyInstallCheckEvent`, `OnIPI_HMIReplyOutPutConfirmationEvent`, `OnIPI_HMIReplyQtApplicationUpdatePrepareEvent`, `OnIPI_HMIReplyReStartReadSpeechEvent`, `OnIPI_HMIReplySdNaviStatusEvent`, `OnIPI_HMIReplyStartUpdateSpeechEvent`, `OnIPI_HMIReplyStopReadSpeechEvent`, `OnIPI_HMIReplyTTSStartUpdateSpeechEvent`, `OnIPI_HMIReplyUsbStorageStatusEvent2`, `OnIPI_HMITPVoiceOutputFinEvent`
    - `IPI_HMIRequestEventReceiver` (45): `OnIPI_HMIASRDictionarySavedEvent`, `OnIPI_HMICancelTPVoiceOutputEvent`, `OnIPI_HMIGetSpeechInfoEvent`, `OnIPI_HMINotifyAndroidDeviceInfoUpdateEvent`, `OnIPI_HMINotifyAppPaneLiveIconUpdateEvent`, `OnIPI_HMINotifyAppStateChangeEvent`, `OnIPI_HMINotifyApplicationStateEvent`, `OnIPI_HMINotifyDeactivateNaviFinEvent`, `OnIPI_HMINotifyEWOccurEvent`, `OnIPI_HMINotifyIOSDeviceInfoUpdateEvent`, `OnIPI_HMINotifyImportEndEvent`, `OnIPI_HMINotifyImportStartEvent`, `OnIPI_HMINotifyMSFilesUpdatedEvent`, `OnIPI_HMINotifyQtApplicationAbnormalEndEvent`, `OnIPI_HMINotifyStartUpdateSpeechEvent`, `OnIPI_HMINotifyStopUpdateSpeechEvent`, `OnIPI_HMINotifyTTSStartUpdateSpeechEvent`, `OnIPI_HMINotifyUserProfileReadyEvent`, `OnIPI_HMINotifyUserProfileSetFinEvent`, `OnIPI_HMIRequestAllEntryDeviceInfoEvent`, `OnIPI_HMIRequestAndroidDeviceInfoEvent`, `OnIPI_HMIRequestConfirmQtAppSettingsFileEvent`, `OnIPI_HMIRequestDataResetStartEvent`, `OnIPI_HMIRequestGetAudioVolumeAllEvent`, `OnIPI_HMIRequestGetAudioVolumeEvent`, `OnIPI_HMIRequestIOSDeviceInfoEvent`, `OnIPI_HMIRequestIPActivityChangeEvent`, `OnIPI_HMIRequestInfoSrcProhibitCancelEvent`, `OnIPI_HMIRequestInfoSrcProhibitEvent`, `OnIPI_HMIRequestInstallCheckEvent`, `OnIPI_HMIRequestQtAppRestartEvent`, `OnIPI_HMIRequestQtApplicationInfoUpdateEvent`, `OnIPI_HMIRequestQtApplicationUpdatePrepareEvent`, `OnIPI_HMIRequestReStartReadSpeechEvent`, `OnIPI_HMIRequestSetAudioVolumeEvent`, `OnIPI_HMIRequestStartUpCarPlayEvent`, `OnIPI_HMIRequestStopReadSpeechEvent`, `OnIPI_HMIRequestTPVoiceOutputEvent`, `OnIPI_HMISaveASRDictionaryEvent`, `OnIPI_HMISoundMixSettingEvent`, `OnIPI_HMISpeechInfoGotEvent`, `OnIPI_HMIStartCameraSwitchingTimeEvent`, `OnIPI_HMISubscribeNotifyCdcDeviceEvent`, `OnIPI_HMISubscribeNotifyUsbStorageEvent2`, `OnIPI_HMIUserProfileChangeEvent`

**Reply event classes (19):** `IPI_HMIReplyAndroidDeviceInfoEvent`, `IPI_HMIReplyAndroidDeviceInfoUpdateEvent`, `IPI_HMIReplyCdcDeviceStatusEvent`, `IPI_HMIReplyConfirmQtAppSettingsFileEvent`, `IPI_HMIReplyEntryDeviceCountEvent`, `IPI_HMIReplyEntryDeviceInfoEvent`, `IPI_HMIReplyEvent`, `IPI_HMIReplyIOSDeviceInfoEvent`, `IPI_HMIReplyIPodDeviceStatusEvent`, `IPI_HMIReplyInstallCheckEvent`, `IPI_HMIReplyMtpDeviceStatusEvent`, `IPI_HMIReplyOutPutConfirmationEvent`, `IPI_HMIReplyQtApplicationUpdatePrepareEvent`, `IPI_HMIReplyReStartReadSpeechEvent`, `IPI_HMIReplySdStorageStatusEvent`, `IPI_HMIReplyStartUpdateSpeechEvent`, `IPI_HMIReplyStopReadSpeechEvent`, `IPI_HMIReplyTTSStartUpdateSpeechEvent`, `IPI_HMIReplyUsbStorageStatusEvent`

**Notify event classes (35):** `IPI_HMINotifyAndroidDeviceInfoUpdateEvent`, `IPI_HMINotifyAppPaneLiveIconUpdateEvent`, `IPI_HMINotifyAppStateChangeEvent`, `IPI_HMINotifyApplicationStateEvent`, `IPI_HMINotifyCdcDeviceStatusEvent`, `IPI_HMINotifyChangeCIEvent`, `IPI_HMINotifyChangeParameterEvent`, `IPI_HMINotifyDeactivateNaviFinEvent`, `IPI_HMINotifyEWOccurEvent`, `IPI_HMINotifyIOSDeviceInfoUpdateEvent`, `IPI_HMINotifyIPodDeviceStatusEvent`, `IPI_HMINotifyImportEndEvent`, `IPI_HMINotifyImportStartEvent`, `IPI_HMINotifyInOutSuspendEndEvent`, `IPI_HMINotifyInOutSuspendEvent`, `IPI_HMINotifyInfoSourceChangeEvent`, `IPI_HMINotifyMSFilesUpdatedEvent`, `IPI_HMINotifyMtpDeviceStatusEvent`, `IPI_HMINotifyQtApplicationAbnormalEndEvent`, `IPI_HMINotifyRmtCtlEvent`, `IPI_HMINotifyRotaryCtlEvent`, `IPI_HMINotifySdStorageStatusEvent`, `IPI_HMINotifyStartUpdateSpeechEvent`, `IPI_HMINotifyStopUpdateSpeechEvent`, `IPI_HMINotifyTTSStartUpdateSpeechEvent`, `IPI_HMINotifyUsbStorageStatusEvent`, `IPI_HMINotifyUserProfileReadyEvent`, `IPI_HMINotifyUserProfileSetFinEvent`, `IPI_HMISubscribeNotifyCdcDeviceEvent`, `IPI_HMISubscribeNotifyIPodDeviceEvent`, `IPI_HMISubscribeNotifyMtpDeviceEvent`, `IPI_HMISubscribeNotifySdStorageEvent`, `IPI_HMISubscribeNotifyUsbStorageEvent`, `IPI_HMI_NotifyBackUPDataFinEvent`, `IPI_HMI_NotifyIniFinEvent`

???+ info "All 122 classes in HMI"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_HMI_NotifyBackUPDataFinEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMI_NotifyIniFinEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIASRDictionarySavedEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIBeepEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMICancelTPVoiceOutputEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMICancelVoiceOutputEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIChangeVoiceOutputMuteEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIDisplayModeUpdateEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIEchoCancelerEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIExtIF` | service/IF | 38 | 26 | 6 | 3 |
    | `IPI_HMIExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_HMIGetSoundInStatusEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIGetSoundOutStatusEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIGetSpeechInfoEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIIncomingCallEvent` | event | 12 | 0 | 8 | 4 |
    | `IPI_HMIInformationSourceChangeEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIInformationSourceChangeResEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIIPNetworkStatusEvent` | event | 5 | 0 | 0 | 5 |
    | `IPI_HMIIPNetworkUsbDeviceInfo` | support | 5 | 0 | 0 | 5 |
    | `IPI_HMIIPodDevice` | support | 20 | 0 | 1 | 5 |
    | `IPI_HMIIPodMessage` | support | 8 | 0 | 0 | 5 |
    | `IPI_HMIIPodSettingInfo` | support | 2 | 0 | 0 | 1 |
    | `IPI_HMIKeyLockEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIManager` | service/IF | 96 | 89 | 0 | 3 |
    | `IPI_HMIMICMuteChangeResEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIMtpNotifyConnection` | support | 5 | 0 | 0 | 5 |
    | `IPI_HMINotifyAndroidDeviceInfoUpdateEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMINotifyApplicationStateEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMINotifyAppPaneLiveIconUpdateEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMINotifyAppStateChangeEvent` | event | 12 | 0 | 5 | 4 |
    | `IPI_HMINotifyCdcDeviceStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMINotifyChangeCIEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyChangeParameterEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyDeactivateNaviFinEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMINotifyEWOccurEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyImportEndEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMINotifyImportStartEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyInfoSourceChangeEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyInOutSuspendEndEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyInOutSuspendEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyIOSDeviceInfoUpdateEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMINotifyIPodDeviceStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMINotifyMSFilesUpdatedEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyMtpDeviceStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMINotifyQtApplicationAbnormalEndEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMINotifyRmtCtlEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyRotaryCtlEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifySdStorageStatusEvent` | event | 12 | 0 | 7 | 5 |
    | `IPI_HMINotifyStartUpdateSpeechEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyStopUpdateSpeechEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyTTSStartUpdateSpeechEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMINotifyUsbStorageStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMINotifyUsbStorageStatusEvent2` | support | 11 | 0 | 7 | 4 |
    | `IPI_HMINotifyUserProfileReadyEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMINotifyUserProfileSetFinEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIOutPutConfirmationEvent` | event | 12 | 0 | 8 | 4 |
    | `IPI_HMIPrepVoiceOutputEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIRepFinishRestartEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIReplyAndroidDeviceInfoEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_HMIReplyAndroidDeviceInfoUpdateEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMIReplyCdcDeviceStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMIReplyConfirmQtAppSettingsFileEvent` | event | 12 | 0 | 6 | 4 |
    | `IPI_HMIReplyEntryDeviceCountEvent` | event | 10 | 0 | 6 | 4 |
    | `IPI_HMIReplyEntryDeviceInfoEvent` | event | 12 | 0 | 8 | 4 |
    | `IPI_HMIReplyEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_HMIReplyEventReceiver` | receiver | 23 | 0 | 20 | 3 |
    | `IPI_HMIReplyInstallCheckEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIReplyIOSDeviceInfoEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_HMIReplyIPodDeviceStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMIReplyMtpDeviceStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMIReplyOutPutConfirmationEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMIReplyQtApplicationUpdatePrepareEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIReplyReStartReadSpeechEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIReplySdStorageStatusEvent` | event | 12 | 0 | 7 | 5 |
    | `IPI_HMIReplyStartUpdateSpeechEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIReplyStopReadSpeechEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIReplyTTSStartUpdateSpeechEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIReplyUsbStorageStatusEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMIReplyUsbStorageStatusEvent2` | support | 11 | 0 | 7 | 4 |
    | `IPI_HMIRequestAllEntryDeviceInfoEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestAndroidDeviceInfoEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMIRequestConfirmQtAppSettingsFileEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIRequestDataResetStartEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMIRequestDiagCommandToHmiEvent` | event | 13 | 0 | 5 | 4 |
    | `IPI_HMIRequestEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_HMIRequestEventReceiver` | receiver | 48 | 0 | 45 | 3 |
    | `IPI_HMIRequestGetAudioVolumeAllEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestGetAudioVolumeEvent` | event | 10 | 0 | 6 | 4 |
    | `IPI_HMIRequestInfoSrcProhibitCancelEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestInfoSrcProhibitEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestInstallCheckEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestIOSDeviceInfoEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_HMIRequestIPActivityChangeEvent` | event | 12 | 0 | 8 | 4 |
    | `IPI_HMIRequestMBCallEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIRequestModeStatusEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIRequestQtApplicationInfoUpdateEvent` | event | 18 | 0 | 4 | 4 |
    | `IPI_HMIRequestQtApplicationUpdatePrepareEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIRequestQtAppRestartEvent` | event | 10 | 0 | 5 | 4 |
    | `IPI_HMIRequestReStartReadSpeechEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestSetAudioVolumeEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_HMIRequestStartUpCarPlayEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestStopReadSpeechEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIRequestTPVoiceOutputEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIRequestVoiceOutputEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMISaveASRDictionaryEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMISendCommandEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMISoundInStatusEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMISoundMixSettingEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMISoundOutStatusEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMISpeechInfoGotEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIStartCameraSwitchingTimeEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMIStorageDevice` | support | 5 | 0 | 0 | 5 |
    | `IPI_HMISubscribeNotifyCdcDeviceEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMISubscribeNotifyIPodDeviceEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMISubscribeNotifyMtpDeviceEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMISubscribeNotifySdStorageEvent` | event | 9 | 0 | 4 | 5 |
    | `IPI_HMISubscribeNotifyUsbStorageEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_HMISubscribeNotifyUsbStorageEvent2` | support | 8 | 0 | 4 | 4 |
    | `IPI_HMITPVoiceOutputFinEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIUserProfileChangeEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIVoiceOutputFinEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_HMIVoiceOutputMuteChangedEvent` | event | 9 | 0 | 5 | 4 |

### ICD

9 classes · 4 event classes · 4 sender fns · 1 static accessor · 2 receiver classes · 11 virtual methods · 47 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_ICD::RequestYYYY`, `IPI_ICD::SubscribeXXXX`, `IPI_ICD::UnsubscribeXXXX`, `IPI_ICDExtIF::NotifyXXXXUpdated`

**Receiver classes:** `IPI_ICDReplyEventReceiver`, `IPI_ICDRequestEventReceiver`

**Reply event classes (1):** `IPI_ICDReplyEvent`

???+ info "All 9 classes in ICD"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_ICD` | service/IF | 10 | 3 | 0 | 3 |
    | `IPI_ICDExtIF` | service/IF | 7 | 1 | 0 | 5 |
    | `IPI_ICDExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_ICDReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_ICDReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_ICDRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_ICDRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_ICDRequestYYYYEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_ICDXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### MAPUPDATE

31 classes · 25 event classes · 28 sender fns · 1 static accessor · 2 receiver classes · 122 virtual methods · 119 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_MapUpdate::AllMapVersionRequest`, `IPI_MapUpdate::FinChangeUserDataEvent`, `IPI_MapUpdate::MapUpdateActivateMap`, `IPI_MapUpdate::MapUpdateBackUpInit`, `IPI_MapUpdate::MapUpdateBackUpInit2`, `IPI_MapUpdate::MapUpdateNotifyInstall`, `IPI_MapUpdate::MapUpdateNotifyInstallCancel`, `IPI_MapUpdate::MapUpdateProtect`, `IPI_MapUpdate::MapUpdateRequestMapAvailable`, `IPI_MapUpdate::MapUpdateRequestMapDisplay`, `IPI_MapUpdate::MapUpdateRequestMapRegionInfo`, `IPI_MapUpdate::NotifySpeechDBInstallEnd`, `IPI_MapUpdate::NotifyStopReadMapFinished`, `IPI_MapUpdate::RequestDiagCommandToMapUpdate`, `IPI_MapUpdate::RequestInstallPermissionDataServer`, `IPI_MapUpdate::SubscribeNotifyMapAvailable`, `IPI_MapUpdate::SubscribeNotifyMapStatus`, `IPI_MapUpdate::SubscribeNotifyMapUpdate`, `IPI_MapUpdate::UnsubscribeNotifyMapAvailable`, `IPI_MapUpdate::UnsubscribeNotifyMapStatus`, `IPI_MapUpdateExtIF::MapUpdateReplyMapAvailable`, `IPI_MapUpdateExtIF::MapUpdateReplyMapDisplay`, `IPI_MapUpdateExtIF::MapUpdateReplyMapRegionInfo`, `IPI_MapUpdateExtIF::NotifyMapAvailableEvent`, `IPI_MapUpdateExtIF::NotifyMapStatusEvent`, `IPI_MapUpdateExtIF::NotifyMapUnavailableEvent`, `IPI_MapUpdateExtIF::NotifyMapUpdateEvent`, `IPI_MapUpdateExtIF::ReplyInstallPermissionDataServer`

**Receiver classes:** `IPI_MapUpdateReplyEventReceiver`, `IPI_MapUpdateRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_MapUpdateReplyEventReceiver` (8): `OnIPI_MapUpdateReplyInstallPermissionDataServerEvent`, `OnIPI_MapUpdateReplyMapAvailableEvent`, `OnIPI_MapUpdateReplyMapDisplayEvent`, `OnIPI_MapUpdateReplyMapRegionInfoEvent`, `OnIPI_NotifyMapAvailableEvent`, `OnIPI_NotifyMapStatusEvent`, `OnIPI_NotifyMapUnavailableEvent`, `OnIPI_NotifyMapUpdateEvent`
    - `IPI_MapUpdateRequestEventReceiver` (14): `OnIPI_MapUpdateFIMActivateMapEvent`, `OnIPI_MapUpdateFIMAllMapVersionRequestEvent`, `OnIPI_MapUpdateFIMBackUpInit2Event`, `OnIPI_MapUpdateFIMBackUpInitEvent`, `OnIPI_MapUpdateFIMCopyProtectionEvent`, `OnIPI_MapUpdateNotifyInstallCancelEvent`, `OnIPI_MapUpdateNotifyInstallEvent`, `OnIPI_MapUpdateNotifySpeechDBInstallEndEvent`, `OnIPI_MapUpdateNotifyStopReadMapFinishedEvent`, `OnIPI_MapUpdateRequestDiagCommandToMapUpdateEvent`, `OnIPI_MapUpdateRequestInstallPermissionDataServerEvent`, `OnIPI_MapUpdateRequestMapAvailableEvent`, `OnIPI_MapUpdateRequestMapDisplayEvent`, `OnIPI_MapUpdateRequestMapRegionInfoEvent`

**Reply event classes (5):** `IPI_MapUpdateReplyEvent`, `IPI_MapUpdateReplyInstallPermissionDataServerEvent`, `IPI_MapUpdateReplyMapAvailableEvent`, `IPI_MapUpdateReplyMapDisplayEvent`, `IPI_MapUpdateReplyMapRegionInfoEvent`

**Notify event classes (8):** `IPI_MapUpdateNotifyInstallCancelEvent`, `IPI_MapUpdateNotifyInstallEvent`, `IPI_MapUpdateNotifyMapAvailableEvent`, `IPI_MapUpdateNotifyMapStatusEvent`, `IPI_MapUpdateNotifyMapUnavailableEvent`, `IPI_MapUpdateNotifyMapUpdateEvent`, `IPI_MapUpdateNotifySpeechDBInstallEndEvent`, `IPI_MapUpdateNotifyStopReadMapFinishedEvent`

???+ info "All 31 classes in MAPUPDATE"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_MapUpdate` | service/IF | 27 | 20 | 0 | 3 |
    | `IPI_MapUpdateExtIF` | service/IF | 12 | 8 | 0 | 3 |
    | `IPI_MapUpdateExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_MapUpdateFIMActivateMapEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_MapUpdateFIMAllMapVersionRequestEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateFIMBackUpInit2Event` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateFIMBackUpInitEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateFIMCopyProtectionEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_MapUpdateFinChangeUserDataEvent` | event | 10 | 0 | 6 | 4 |
    | `IPI_MapUpdateNotifyInstallCancelEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifyInstallEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifyMapAvailableEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifyMapStatusEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifyMapUnavailableEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifyMapUpdateEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifySpeechDBInstallEndEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateNotifyStopReadMapFinishedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateRegionInfo` | support | 4 | 0 | 0 | 4 |
    | `IPI_MapUpdateReplyEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_MapUpdateReplyEventReceiver` | receiver | 11 | 0 | 8 | 3 |
    | `IPI_MapUpdateReplyInstallPermissionDataServerEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateReplyMapAvailableEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateReplyMapDisplayEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateReplyMapRegionInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateRequestDiagCommandToMapUpdateEvent` | event | 11 | 0 | 7 | 4 |
    | `IPI_MapUpdateRequestEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_MapUpdateRequestEventReceiver` | receiver | 17 | 0 | 14 | 3 |
    | `IPI_MapUpdateRequestInstallPermissionDataServerEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateRequestMapAvailableEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_MapUpdateRequestMapDisplayEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_MapUpdateRequestMapRegionInfoEvent` | event | 9 | 0 | 4 | 4 |

### MIRRORLINK

24 classes · 19 event classes · 16 sender fns · 1 static accessor · 2 receiver classes · 79 virtual methods · 103 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_MirrorLink::GetMLAppCatFilterData`, `IPI_MirrorLink::GetMLAppDetail`, `IPI_MirrorLink::GetMLAppList`, `IPI_MirrorLink::GetMLDAPStatusData`, `IPI_MirrorLink::GetMLRTPClientData`, `IPI_MirrorLink::GetMLRTPClientStatus`, `IPI_MirrorLink::GetMLUSBData`, `IPI_MirrorLink::GetMLVNCClientData`, `IPI_MirrorLink::GetMLVNCClientStatus`, `IPI_MirrorLink::GetMLVNCServerData`, `IPI_MirrorLink::NotifyA2DPStatus`, `IPI_MirrorLink::NotifyIpReset`, `IPI_MirrorLink::RequestDiagCommandToMirrorLink`, `IPI_MirrorLink::RequestStartEndAudioSource`, `IPI_MirrorLink::SetMLAppCatFilterData`, `IPI_MirrorLink::SetMLVNCClientData`

**Receiver classes:** `IPI_MirrorLinkReplyEventReceiver`, `IPI_MirrorLinkRequestEventReceiver`

**Reply event classes (1):** `IPI_MirrorLinkReplyEvent`

**Notify event classes (2):** `IPI_ML_NotifyA2DPStatusEvent`, `IPI_ML_NotifyIpResetEvent`

???+ info "All 24 classes in MIRRORLINK"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_MIRIpResetedEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_MirrorLink` | service/IF | 23 | 16 | 0 | 3 |
    | `IPI_MirrorLinkExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_MirrorLinkExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_MirrorLinkReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_MirrorLinkReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_MirrorLinkRequestDiagCommandToMirrorLinkEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_MirrorLinkRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_MirrorLinkRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_ML_GetMLAppCatFilterEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLAppDetailEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_ML_GetMLAppListEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLDAPStatusDataEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLRTPClientDataEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLRTPClientStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLUSBDataEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLVNCClientDataEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLVNCClientStatusEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_GetMLVNCServerDataEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_ML_NotifyA2DPStatusEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_ML_NotifyIpResetEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_ML_RequestStartEndAudioSourceEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_ML_SetMLAppCatFilterEvent` | event | 9 | 0 | 5 | 4 |
    | `IPI_ML_SetMLVNCClientDataEvent` | event | 9 | 0 | 5 | 4 |

### MISC

13 classes · 8 event classes · 6 sender fns · 1 static accessor · 2 receiver classes · 27 virtual methods · 71 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Misc::NotifyDisplayPanelInfo`, `IPI_Misc::NotifyDisplayRearCameraFin`, `IPI_Misc::NotifyEcoUploadCompleted`, `IPI_Misc::NotifyWarningLampUploadCompleted`, `IPI_Misc::RequestEcoData`, `IPI_Misc::RequestWarningLampData`

**Receiver classes:** `IPI_MiscReplyEventReceiver`, `IPI_MiscRequestEventReceiver`

**Reply event classes (1):** `IPI_MiscReplyEvent`

**Notify event classes (3):** `IPI_MiscNotifyDisplayRearCameraFinEvent`, `IPI_MiscNotifyEcoUploadCompletedEvent`, `IPI_MiscNotifyWarningLampUploadCompletedEvent`

???+ info "All 13 classes in MISC"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Misc` | service/IF | 13 | 6 | 0 | 3 |
    | `IPI_MiscDisplayPanelInfoEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_MiscExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_MiscExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_MiscNotifyDisplayRearCameraFinEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_MiscNotifyEcoUploadCompletedEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_MiscNotifyWarningLampUploadCompletedEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_MiscReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_MiscReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_MiscRequestEcoDataEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_MiscRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_MiscRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_MiscRequestWarningLampDataEvent` | event | 12 | 0 | 4 | 6 |

### MSG

21 classes · 16 event classes · 15 sender fns · 0 static accessors · 2 receiver classes · 64 virtual methods · 119 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_MSG::GetInstance`, `IPI_MSG::InformationSourceChange`, `IPI_MSG::RequestConfirmProfileDown`, `IPI_MSG::RequestDiagCommandToMsg`, `IPI_MSG::RequestEndMBeCall`, `IPI_MSG::RequestMsgDownload`, `IPI_MSG::RequestReadySMS`, `IPI_MSG::RequestSendSMS`, `IPI_MSG::RequestStartMBeCall`, `IPI_MSGExtIF::NotifyResponseConfirmProfileDown`, `IPI_MSGExtIF::NotifyResponseEndMBeCall`, `IPI_MSGExtIF::NotifyResponseMsgDownload`, `IPI_MSGExtIF::NotifyResponseReadySMS`, `IPI_MSGExtIF::NotifyResponseSendSMS`, `IPI_MSGExtIF::NotifyResponseStartMBeCall`

**Receiver classes:** `IPI_MSGReplyEventReceiver`, `IPI_MSGRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_MSGReplyEventReceiver` (1): `OnIPI_MSGResponseConfirmProfileDownEvent`
    - `IPI_MSGRequestEventReceiver` (3): `OnIPI_MSGInformationSourceChangeEvent`, `OnIPI_MSGRequestConfirmProfileDownEvent`, `OnIPI_MSGRequestDiagCommandToMsgEvent`

**Reply event classes (1):** `IPI_MSGReplyEvent`

???+ info "All 21 classes in MSG"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_MSG` | service/IF | 15 | 9 | 1 | 3 |
    | `IPI_MSGExtIF` | service/IF | 12 | 6 | 0 | 5 |
    | `IPI_MSGExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_MSGInformationSourceChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_MSGReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_MSGReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_MSGRequestConfirmProfileDownEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_MSGRequestDiagCommandToMsgEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_MSGRequestEndMBeCallEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_MSGRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_MSGRequestEventReceiver` | receiver | 8 | 0 | 3 | 5 |
    | `IPI_MSGRequestMsgDownloadEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_MSGRequestReadySMSEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_MSGRequestSendSMSEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_MSGRequestStartMBeCallEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_MSGResponseConfirmProfileDownEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_MSGResponseEndMBeCallEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_MSGResponseMsgDownloadEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_MSGResponseReadySMSEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_MSGResponseSendSMSEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_MSGResponseStartMBeCallEvent` | event | 12 | 0 | 4 | 6 |

### NAVI

81 classes · 67 event classes · 81 sender fns · 1 static accessor · 2 receiver classes · 336 virtual methods · 465 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Navi::CancelGetCompleteRouteInfo`, `IPI_Navi::DeactivateNavi`, `IPI_Navi::GetCompleteRouteInfo`, `IPI_Navi::GetCurrentGPS`, `IPI_Navi::GetDestination`, `IPI_Navi::GetEstimatedArrivalTime`, `IPI_Navi::GetItineraryInfo`, `IPI_Navi::GetMapFavoriteInitialInfo`, `IPI_Navi::GetNaviStatus`, `IPI_Navi::GetRoute`, `IPI_Navi::GetRoutePoints`, `IPI_Navi::ImportDestAndRoutes`, `IPI_Navi::NotifyAudioStatusChange`, `IPI_Navi::NotifyBrowsingExit`, `IPI_Navi::NotifyChangeTpegUrl`, `IPI_Navi::NotifyGetCompleteTpegUrl`, `IPI_Navi::NotifyLowFuel`, `IPI_Navi::NotifyReStartReadMap`, `IPI_Navi::NotifyWarnForDrvr`, `IPI_Navi::OutPutConfirmationEventRes`, `IPI_Navi::RequestAddressInfo`, `IPI_Navi::RequestCheckExistenceAddress`, `IPI_Navi::RequestDiagCommandToNavi`, `IPI_Navi::RequestExchangeAbort`, `IPI_Navi::RequestGPSIntervalSetting`, `IPI_Navi::RequestGPSNotificationStartStop`, `IPI_Navi::RequestNaviSoftwareVersion`, `IPI_Navi::RequestProducedExchangeData`, `IPI_Navi::RequestProducedExchangeStart`, `IPI_Navi::RequestRequiredExchangeStart`, `IPI_Navi::RequestStopReadMap`, `IPI_Navi::SetDestination`, `IPI_Navi::SetItineraryInfo`, `IPI_Navi::SetRoute`, `IPI_Navi::StartSensorRecord`, `IPI_Navi::StopSensorRecord`, `IPI_Navi::SubscribeADASMessage`, `IPI_Navi::SubscribeCurrPosUpdated`, `IPI_Navi::SubscribeLocDiagInfo`, `IPI_Navi::SubscribeLocationDataInformation`, `IPI_Navi::SubscribeLocationInformation`, `IPI_Navi::SubscribeMBDealerShip`, `IPI_Navi::SubscribeMapStatus`, `IPI_Navi::SubscribeVehicleDataInformation`, `IPI_Navi::UnsubscribeADASMessage`, `IPI_Navi::UnsubscribeCurrPosUpdated`, `IPI_Navi::UnsubscribeLocDiagInfo`, `IPI_Navi::UnsubscribeLocationDataInformation`, `IPI_Navi::UnsubscribeLocationInformation`, `IPI_Navi::UnsubscribeMBDealerShip`, `IPI_Navi::UnsubscribeMapStatus`, `IPI_Navi::UnsubscribeVehicleDataInformation`, `IPI_NaviExtIF::NotifyADASMessage`, `IPI_NaviExtIF::NotifyCurrPosUpdated`, `IPI_NaviExtIF::NotifyExistenceAddressChecked`, `IPI_NaviExtIF::NotifyLocDiagInfo`, `IPI_NaviExtIF::NotifyLocationDataInformation`, `IPI_NaviExtIF::NotifyLocationInformation`, `IPI_NaviExtIF::NotifyMBDealerShipChanged`, `IPI_NaviExtIF::NotifyMapStatusChanged`, `IPI_NaviExtIF::NotifyVehicleDataInformation`, `IPI_NaviExtIF::ReplyAddressInfo`, `IPI_NaviExtIF::ReplyGPSIntervalSetting`, `IPI_NaviExtIF::ReplyGPSNotificationStartStop`, `IPI_NaviExtIF::ReplyGetCompleteRouteInfo`, `IPI_NaviExtIF::ReplyGetCurrentGPS`, `IPI_NaviExtIF::ReplyGetDestination`, `IPI_NaviExtIF::ReplyGetEstimatedArrivalTime`, `IPI_NaviExtIF::ReplyGetItineraryInfo`, `IPI_NaviExtIF::ReplyGetMapFavoriteInitialInfo`, `IPI_NaviExtIF::ReplyGetNaviStatus`, `IPI_NaviExtIF::ReplyGetRoute`, `IPI_NaviExtIF::ReplyGetRoutePoints`, `IPI_NaviExtIF::ReplyImportDestAndRoutes`, `IPI_NaviExtIF::ReplyNaviSoftwareVersion`, `IPI_NaviExtIF::ReplyProducedExchangeData`, `IPI_NaviExtIF::ReplyProducedExchangeStart`, `IPI_NaviExtIF::ReplyRequiredExchangeStart`, `IPI_NaviExtIF::ReplySetDestination`, `IPI_NaviExtIF::ReplySetItineraryInfo`, `IPI_NaviExtIF::ReplySetRoute`

**Receiver classes:** `IPI_NaviReplyEventReceiver`, `IPI_NaviRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_NaviReplyEventReceiver` (21): `OnIPI_NaviADASMessageEvent`, `OnIPI_NaviExistenceAddressCheckedEvent`, `OnIPI_NaviLocDiagInfoEvent`, `OnIPI_NaviLocationDataInformationEvent`, `OnIPI_NaviLocationInformationEvent`, `OnIPI_NaviMBDealerShipChangedEvent`, `OnIPI_NaviReplyGetCompleteRouteInfo`, `OnIPI_NaviReplyGetCurrentGPS`, `OnIPI_NaviReplyGetDestination`, `OnIPI_NaviReplyGetEstimatedArrivalTime`, `OnIPI_NaviReplyGetItineraryInfo`, `OnIPI_NaviReplyGetMapFavoriteInitialInfo`, `OnIPI_NaviReplyGetNaviStatus`, `OnIPI_NaviReplyGetRoute`, `OnIPI_NaviReplyGetRoutePoints`, `OnIPI_NaviReplyImportDestAndRoutes`, `OnIPI_NaviReplyNaviSoftwareVersionEvent`, `OnIPI_NaviReplySetDestination`, `OnIPI_NaviReplySetItineraryInfo`, `OnIPI_NaviReplySetRoute`, `OnIPI_NaviVehicleDataInformationEvent`
    - `IPI_NaviRequestEventReceiver` (27): `OnIPI_NaviCancelGetCompleteRouteInfo`, `OnIPI_NaviCheckExistenceAddressEvent`, `OnIPI_NaviDeactivateNavi`, `OnIPI_NaviGetCompleteRouteInfo`, `OnIPI_NaviGetCurrentGPS`, `OnIPI_NaviGetDestination`, `OnIPI_NaviGetEstimatedArrivalTime`, `OnIPI_NaviGetItineraryInfo`, `OnIPI_NaviGetMapFavoriteInitialInfo`, `OnIPI_NaviGetNaviStatus`, `OnIPI_NaviGetRoute`, `OnIPI_NaviGetRoutePoints`, `OnIPI_NaviImportDestAndRoutes`, `OnIPI_NaviNotifyBrowsingExit`, `OnIPI_NaviNotifyChangeTpegUrlEvent`, `OnIPI_NaviNotifyGetCompleteTpegUrl`, `OnIPI_NaviNotifyLowFuel`, `OnIPI_NaviNotifyReStartReadMapEvent`, `OnIPI_NaviNotifyWarnForDrvr`, `OnIPI_NaviRequestDiagCommandToNavi`, `OnIPI_NaviRequestNaviSoftwareVersionEvent`, `OnIPI_NaviRequestStopReadMapEvent`, `OnIPI_NaviSetDestination`, `OnIPI_NaviSetItineraryInfo`, `OnIPI_NaviSetRoute`, `OnIPI_NaviStartSensorRecord`, `OnIPI_NaviStopSensorRecord`

**Reply event classes (20):** `IPI_NaviAddressInfoReplyEvent`, `IPI_NaviExchangeDataReplyEvent`, `IPI_NaviExchangeStartReplyEvent`, `IPI_NaviGPSIntervalSettingReplyEvent`, `IPI_NaviGPSNotificationStartStopReplyEvent`, `IPI_NaviReplyEvent`, `IPI_NaviReplyGetCompleteRouteInfoEvent`, `IPI_NaviReplyGetCurrentGPSEvent`, `IPI_NaviReplyGetDestinationEvent`, `IPI_NaviReplyGetEstimatedArrivalTimeEvent`, `IPI_NaviReplyGetItineraryInfoEvent`, `IPI_NaviReplyGetMapFavoriteInitialInfoEvent`, `IPI_NaviReplyGetNaviStatusEvent`, `IPI_NaviReplyGetRouteEvent`, `IPI_NaviReplyGetRoutePointsEvent`, `IPI_NaviReplyImportDestAndRoutesEvent`, `IPI_NaviReplyNaviSoftwareVersionEvent`, `IPI_NaviReplySetDestinationEvent`, `IPI_NaviReplySetItineraryInfoEvent`, `IPI_NaviReplySetRouteEvent`

**Notify event classes (6):** `IPI_NaviNotifyBrowsingExitEvent`, `IPI_NaviNotifyChangeTpegUrlEvent`, `IPI_NaviNotifyGetCompleteTpegUrlEvent`, `IPI_NaviNotifyLowFuelEvent`, `IPI_NaviNotifyReStartReadMapEvent`, `IPI_NaviNotifyWarnForDrvrEvent`

???+ info "All 81 classes in NAVI"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Navi` | service/IF | 59 | 52 | 0 | 3 |
    | `IPI_NAVI_AudioStatusChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_NAVI_OutPutConfirmationEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NAVI_TPEG_URL_INFO` | support | 4 | 0 | 0 | 4 |
    | `IPI_NaviADASMessageEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_NaviAddressInfoReplyEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviAddressInfoRequestEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviCancelGetCompleteRouteInfoEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviCheckExistenceAddressEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_NaviCheckExistenceAddressInfo` | support | 16 | 0 | 3 | 5 |
    | `IPI_NaviContainerInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_NaviContainerInfoLinkID` | support | 8 | 0 | 3 | 5 |
    | `IPI_NaviContainerInfoMapInfo` | support | 8 | 0 | 3 | 5 |
    | `IPI_NaviCruiseInfoUploadedEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_NaviCurrPos` | support | 22 | 0 | 3 | 5 |
    | `IPI_NaviCurrPosUpdatedEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_NaviDeactivateNaviEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviExchangeAbortEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviExchangeDataEvent` | event | 21 | 0 | 4 | 6 |
    | `IPI_NaviExchangeDataReplyEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_NaviExchangeStartEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_NaviExchangeStartReplyEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_NaviExistenceAddressCheckedEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_NaviExistenceAddressCheckedInfo` | support | 5 | 0 | 0 | 5 |
    | `IPI_NaviExtIF` | service/IF | 35 | 29 | 0 | 5 |
    | `IPI_NaviExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_NaviGetCompleteRouteInfoEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviGetCruiseInfoEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_NaviGetCurrentGPSEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetDestinationEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetEstimatedArrivalTimeEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetItineraryInfoEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetMapFavoriteInitialInfoEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetNaviStatusEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetRouteEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGetRoutePointsEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviGpgsvSentence` | support | 9 | 0 | 3 | 5 |
    | `IPI_NaviGpgsvSentenceList` | support | 12 | 0 | 3 | 5 |
    | `IPI_NaviGPSIntervalSettingReplyEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviGPSIntervalSettingRequestEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviGPSNotificationStartStopReplyEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviGPSNotificationStartStopRequestEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviImportDestAndRoutesEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviLocationDataInformationEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_NaviLocationInformationEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_NaviLocDiagInfoEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_NaviMapStatusChangedEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviMBDealerShipChangedEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviNotifyBrowsingExitEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviNotifyChangeTpegUrlEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviNotifyGetCompleteTpegUrlEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviNotifyLowFuelEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_NaviNotifyReStartReadMapEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviNotifyWarnForDrvrEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_NaviReplyEventReceiver` | receiver | 26 | 0 | 21 | 5 |
    | `IPI_NaviReplyGetCompleteRouteInfoEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetCurrentGPSEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetDestinationEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetEstimatedArrivalTimeEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetItineraryInfoEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetMapFavoriteInitialInfoEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetNaviStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetRouteEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyGetRoutePointsEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyImportDestAndRoutesEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplyNaviSoftwareVersionEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NaviReplySetDestinationEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplySetItineraryInfoEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviReplySetRouteEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviRequestDiagCommandToNaviEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_NaviRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_NaviRequestEventReceiver` | receiver | 32 | 0 | 27 | 5 |
    | `IPI_NaviRequestNaviSoftwareVersionEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviRequestStopReadMapEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviSetDestinationEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviSetItineraryInfoEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviSetRouteEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviStartSensorRecordEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NaviStopSensorRecordEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NaviVehicleDataInformationEvent` | event | 11 | 0 | 4 | 6 |

### OTA

20 classes · 15 event classes · 13 sender fns · 1 static accessor · 2 receiver classes · 68 virtual methods · 87 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_OTAManager::NotifyChangeMapInfo`, `IPI_OTAManager::NotifyIPLMStatus`, `IPI_OTAManager::NotifyInstallStatus`, `IPI_OTAManager::NotifyInstallStatusEx`, `IPI_OTAManager::NotifyMapFavorite`, `IPI_OTAManager::NotifyMapVersion`, `IPI_OTAManager::NotifyQtAplStatus`, `IPI_OTAManager::RequestInstallPermission`, `IPI_OTAManager::RequestMapFavoriteInfo`, `IPI_OTAManager::RequestQtAppInfo`, `IPI_OTAManagerExtIF::ReplyInstallPermission`, `IPI_OTAManagerExtIF::ReplyMapFavoriteInfo`, `IPI_OTAManagerExtIF::ReplyQtAppInfo`

**Receiver classes:** `IPI_OTAManagerReplyEventReceiver`, `IPI_OTAManagerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_OTAManagerReplyEventReceiver` (10): `OnIPI_OTAInstallStatusEvent`, `OnIPI_OTAInstallStatusExEvent`, `OnIPI_OTANotifyChangeMapInfoEvent`, `OnIPI_OTANotifyIPLMStatusEvent`, `OnIPI_OTANotifyMapFavoriteEvent`, `OnIPI_OTANotifyMapVersionEvent`, `OnIPI_OTANotifyQtAplStatusEvent`, `OnIPI_OTAReplyInstallPermissionEvent`, `OnIPI_OTAReplyMapFavoriteInfoEvent`, `OnIPI_OTAReplyQtAppInfoEvent`
    - `IPI_OTAManagerRequestEventReceiver` (3): `OnIPI_OTARequestInstallPermissionEvent`, `OnIPI_OTARequestMapFavoriteInfoEvent`, `OnIPI_OTARequestQtAppInfoEvent`

**Reply event classes (4):** `IPI_OTAManagerReplyEvent`, `IPI_OTAReplyInstallPermissionEvent`, `IPI_OTAReplyMapFavoriteInfoEvent`, `IPI_OTAReplyQtAppInfoEvent`

**Notify event classes (5):** `IPI_OTANotifyChangeMapInfoEvent`, `IPI_OTANotifyIPLMStatusEvent`, `IPI_OTANotifyMapFavoriteEvent`, `IPI_OTANotifyMapVersionEvent`, `IPI_OTANotifyQtAplStatusEvent`

???+ info "All 20 classes in OTA"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_OTAInstallStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTAInstallStatusExEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTAManager` | service/IF | 17 | 10 | 0 | 3 |
    | `IPI_OTAManagerExtIF` | service/IF | 9 | 3 | 0 | 5 |
    | `IPI_OTAManagerExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_OTAManagerReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_OTAManagerReplyEventReceiver` | receiver | 15 | 0 | 10 | 5 |
    | `IPI_OTAManagerRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_OTAManagerRequestEventReceiver` | receiver | 8 | 0 | 3 | 5 |
    | `IPI_OTANotifyChangeMapInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTANotifyIPLMStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTANotifyMapFavoriteEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTANotifyMapVersionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTANotifyQtAplStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTAReplyInstallPermissionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTAReplyMapFavoriteInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTAReplyQtAppInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTARequestInstallPermissionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_OTARequestMapFavoriteInfoEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_OTARequestQtAppInfoEvent` | event | 18 | 0 | 4 | 4 |

### PLAYER

13 classes · 8 event classes · 8 sender fns · 0 static accessors · 2 receiver classes · 49 virtual methods · 61 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_PLAYER::RequestReleaseResource`, `IPI_PLAYER::RequestStopCDDB`, `IPI_PLAYER::ResartCDDB`, `IPI_PLAYER::SubscribeVRDictionaryUpdateEvent`, `IPI_PLAYER::UnSubscribeVRDictionaryUpdateEvent`, `IPI_PlayerExtIF::NotifyVRDictionaryUpdate`, `IPI_PlayerExtIF::ReplyStopCDDB`, `IPI_PlayerExtIF::ResponseReleaseResource`

**Receiver classes:** `IPI_PlayerReplyEventReceiver`, `IPI_PlayerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_PlayerReplyEventReceiver` (2): `OnIPI_PlayerResponseReleaseResourceEvent`, `OnIPI_PlayerStopCDDB`

**Reply event classes (2):** `IPI_PlayerReplyEvent`, `IPI_PlayerReplyStopCDDBEvent`

???+ info "All 13 classes in PLAYER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_PLAYER` | service/IF | 12 | 5 | 0 | 3 |
    | `IPI_Player_VRDictionaryUpdateEvent` | event | 21 | 0 | 14 | 6 |
    | `IPI_PlayerExtIF` | service/IF | 9 | 3 | 0 | 5 |
    | `IPI_PlayerExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_PlayerReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_PlayerReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_PlayerReplyStopCDDBEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_PlayerRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_PlayerRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_PlayerRequestReleaseResourceEvent` | event | 12 | 0 | 8 | 4 |
    | `IPI_PlayerRequestStopCDDBEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_PlayerResponseReleaseResourceEvent` | event | 14 | 0 | 10 | 4 |
    | `IPI_PlayerRestartCDDBEvent` | event | 8 | 0 | 4 | 4 |

### QTARBITER

28 classes · 23 event classes · 21 sender fns · 1 static accessor · 2 receiver classes · 87 virtual methods · 161 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_QtArbiter::InformationSourceChange`, `IPI_QtArbiter::InformationSourceInterrupt`, `IPI_QtArbiter::NotifyADBStateUpdate`, `IPI_QtArbiter::NotifyAppSettingsUpdate`, `IPI_QtArbiter::NotifyChangeUnitFormat`, `IPI_QtArbiter::NotifyDataSharingSettingUpdate`, `IPI_QtArbiter::NotifyInstall`, `IPI_QtArbiter::NotifyInstallCancel`, `IPI_QtArbiter::NotifyNaviDestinationReached`, `IPI_QtArbiter::NotifyNaviStatus`, `IPI_QtArbiter::NotifyQtApplicationInfoUpdated`, `IPI_QtArbiter::NotifyRecentSource`, `IPI_QtArbiter::NotifyTouchEvent`, `IPI_QtArbiter::NotifyTripComputerDataUpdate`, `IPI_QtArbiter::RequestActivateQtApplication`, `IPI_QtArbiter::RequestDeactivateQtApplication`, `IPI_QtArbiter::RequestQtApplicationId`, `IPI_QtArbiter::RequestResumeQtApplication`, `IPI_QtArbiterExtIF::NotifyActivateQtApplication`, `IPI_QtArbiterExtIF::NotifyDeactivateQtApplication`, `IPI_QtArbiterExtIF::NotifyQtApplicationId`

**Receiver classes:** `IPI_QtArbiterReplyEventReceiver`, `IPI_QtArbiterRequestEventReceiver`

**Reply event classes (1):** `IPI_QtArbiterReplyEvent`

**Notify event classes (15):** `IPI_QtArbiterNotifyADBStateUpdateEvent`, `IPI_QtArbiterNotifyActivateQtApplicationEvent`, `IPI_QtArbiterNotifyAppSettingsUpdateEvent`, `IPI_QtArbiterNotifyChangeUnitFormatEvent`, `IPI_QtArbiterNotifyDataSharingSettingUpdateEvent`, `IPI_QtArbiterNotifyDeactivateQtApplicationEvent`, `IPI_QtArbiterNotifyInstallCancelEvent`, `IPI_QtArbiterNotifyInstallEvent`, `IPI_QtArbiterNotifyNaviDestinationReachedEvent`, `IPI_QtArbiterNotifyNaviStatusEvent`, `IPI_QtArbiterNotifyQtApplicationIdEvent`, `IPI_QtArbiterNotifyQtApplicationInfoUpdatedEvent`, `IPI_QtArbiterNotifyRecentSourceEvent`, `IPI_QtArbiterNotifyTouchEvent`, `IPI_QtArbiterNotifyTripComputerDataUpdateEvent`

???+ info "All 28 classes in QTARBITER"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_QtArbiter` | service/IF | 25 | 18 | 0 | 3 |
    | `IPI_QtArbiterExtIF` | service/IF | 9 | 3 | 0 | 5 |
    | `IPI_QtArbiterExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_QtArbiterInformationSourceChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_QtArbiterInformationSourceInterruptEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyActivateQtApplicationEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyADBStateUpdateEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyAppSettingsUpdateEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyChangeUnitFormatEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyDataSharingSettingUpdateEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyDeactivateQtApplicationEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyInstallCancelEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyInstallEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyNaviDestinationReachedEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyNaviStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyQtApplicationIdEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyQtApplicationInfoUpdatedEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyRecentSourceEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyTouchEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_QtArbiterNotifyTripComputerDataUpdateEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_QtArbiterReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_QtArbiterReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_QtArbiterRequestActivateQtApplicationEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_QtArbiterRequestDeactivateQtApplicationEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_QtArbiterRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_QtArbiterRequestQtApplicationIdEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_QtArbiterRequestResumeQtApplicationEvent` | event | 13 | 0 | 4 | 6 |

### RADIO

17 classes · 11 event classes · 10 sender fns · 1 static accessor · 2 receiver classes · 48 virtual methods · 92 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Radio::ReqExDeviceDataResetEvent`, `IPI_Radio::RequestAMFrequency`, `IPI_Radio::RequestTAStatus`, `IPI_Radio::SubscribeAMFrequencyChanged`, `IPI_Radio::SubscribeXXXX`, `IPI_Radio::UnsubscribeAMFrequencyChanged`, `IPI_Radio::UnsubscribeXXXX`, `IPI_RadioExtIF::NotifyAMFrequencyChanged`, `IPI_RadioExtIF::NotifyTAStatus`, `IPI_RadioExtIF::ReplyAMFrequencyChanged`

**Receiver classes:** `IPI_RadioReplyEventReceiver`, `IPI_RadioRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_RadioReplyEventReceiver` (2): `OnIPI_RadioAMFrequencyChangedEvent`, `OnIPI_RadioReplyAMFrequencyChangedEvent`

**Reply event classes (2):** `IPI_RadioReplyAMFrequencyChangedEvent`, `IPI_RadioReplyEvent`

**Notify event classes (1):** `IPI_RadioNotifyTAStatusEvent`

???+ info "All 17 classes in RADIO"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Radio` | service/IF | 16 | 7 | 2 | 3 |
    | `IPI_RadioAMFrequencyChangedEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_RadioExtIF` | service/IF | 9 | 3 | 0 | 5 |
    | `IPI_RadioExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_RadioNotifyTAStatusEvent` | event | 12 | 0 | 5 | 6 |
    | `IPI_RadioReplyAMFrequencyChangedEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_RadioReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_RadioReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_RadioReqExDeviceDataResetEvent` | event | 12 | 0 | 5 | 6 |
    | `IPI_RadioRequestAMFrequencyEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_RadioRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_RadioRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_RadioRequestTAStatusEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_RadioRequestYYYYEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_RadioStationInfo` | support | 15 | 0 | 3 | 5 |
    | `IPI_RadioStationInfoEvent` | event | 18 | 0 | 4 | 6 |
    | `IPI_RadioXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### RESOURCE

15 classes · 10 event classes · 8 sender fns · 1 static accessor · 2 receiver classes · 38 virtual methods · 83 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_ResourceManager::NotifyReleaseResource`, `IPI_ResourceManager::NotifyTileApplicationChange`, `IPI_ResourceManager::RequestMemoryResource`, `IPI_ResourceManager::RequestResource`, `IPI_ResourceManager::ResponseReleaseResource`, `IPI_ResourceManagerExtIF::RequestReleaseResource`, `IPI_ResourceManagerExtIF::ResponseMemoryResource`, `IPI_ResourceManagerExtIF::ResponseResource`

**Receiver classes:** `IPI_ResourceManagerReplyEventReceiver`, `IPI_ResourceManagerRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_ResourceManagerReplyEventReceiver` (1): `OnIPI_ResourceManagerResponseMemoryResourceEvent`
    - `IPI_ResourceManagerRequestEventReceiver` (2): `OnIPI_ResourceManagerNotifyTileApplicationChangeEvent`, `OnIPI_ResourceManagerRequestMemoryResourceEvent`

**Reply event classes (1):** `IPI_ResourceManagerReplyEvent`

**Notify event classes (2):** `IPI_ResourceManagerNotifyReleaseResourceEvent`, `IPI_ResourceManagerNotifyTileApplicationChangeEvent`

???+ info "All 15 classes in RESOURCE"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_ResourceManager` | service/IF | 12 | 5 | 0 | 3 |
    | `IPI_ResourceManagerExtIF` | service/IF | 9 | 3 | 0 | 5 |
    | `IPI_ResourceManagerExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_ResourceManagerNotifyReleaseResourceEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ResourceManagerNotifyTileApplicationChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_ResourceManagerReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_ResourceManagerReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_ResourceManagerRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_ResourceManagerRequestEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_ResourceManagerRequestMemoryResourceEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_ResourceManagerRequestReleaseResourceEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ResourceManagerRequestResourceEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_ResourceManagerResponseMemoryResourceEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ResourceManagerResponseReleaseResourceEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_ResourceManagerResponseResourceEvent` | event | 16 | 0 | 4 | 6 |

### TEL

36 classes · 28 event classes · 50 sender fns · 1 static accessor · 2 receiver classes · 117 virtual methods · 206 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_TEL::NotifyDirInfo`, `IPI_TEL::RequestConfirmDisconnectProfile`, `IPI_TEL::RequestDiagCommandToTel`, `IPI_TEL::RequestDownloadStop`, `IPI_TEL::RequestECallEntryInfo`, `IPI_TEL::RequestGetLineStatus`, `IPI_TEL::RequestInOutSuspend`, `IPI_TEL::RequestInOutSuspendEnd`, `IPI_TEL::RequestMBCallMuteRes`, `IPI_TEL::RequestSCallEntryInfo`, `IPI_TEL::RequestStartVCS`, `IPI_TEL::SubscribeADBDownloadRejectStatus`, `IPI_TEL::SubscribeADBDownloadStatus`, `IPI_TEL::SubscribeConnectDeviceStatus`, `IPI_TEL::SubscribeDisconnectDeviceStatus`, `IPI_TEL::SubscribeDownloadStopNotify`, `IPI_TEL::SubscribeECallEntryInfoNotify`, `IPI_TEL::SubscribeECallEntryUpdateNotify`, `IPI_TEL::SubscribeMasterPhoneChangeEvent`, `IPI_TEL::SubscribeNotifyLineAndRoamingStatus`, `IPI_TEL::SubscribeSCallEntryInfoNotify`, `IPI_TEL::SubscribeSCallEntryUpdateNotify`, `IPI_TEL::SubscribeTELDeviceListStatus`, `IPI_TEL::UnsubscribeADBDownloadRejectStatus`, `IPI_TEL::UnsubscribeADBDownloadStatus`, `IPI_TEL::UnsubscribeConnectDeviceStatus`, `IPI_TEL::UnsubscribeDisconnectDeviceStatus`, `IPI_TEL::UnsubscribeDownloadStopNotify`, `IPI_TEL::UnsubscribeECallEntryInfoNotify`, `IPI_TEL::UnsubscribeECallEntryUpdateNotify`, `IPI_TEL::UnsubscribeMasterPhoneChangeEvent`, `IPI_TEL::UnsubscribeNotifyLineAndRoamingStatus`, `IPI_TEL::UnsubscribeSCallEntryInfoNotify`, `IPI_TEL::UnsubscribeSCallEntryUpdateNotify`, `IPI_TEL::UnsubscribeTELDeviceListStatus`, `IPI_TELExtIF::NotifyADBDownloadRejectStatus`, `IPI_TELExtIF::NotifyADBDownloadStatus`, `IPI_TELExtIF::NotifyADBMasterPhoneChange`, `IPI_TELExtIF::NotifyBTDConnectStatus`, `IPI_TELExtIF::NotifyBTDDisconnectStatus`, `IPI_TELExtIF::NotifyDownloadStop`, `IPI_TELExtIF::NotifyECallEntryInfo`, `IPI_TELExtIF::NotifyECallEntryUpdate`, `IPI_TELExtIF::NotifyGetLine`, `IPI_TELExtIF::NotifyLineAndRoamingStatus`, `IPI_TELExtIF::NotifyResponseConfirmDisconnectProfile`, `IPI_TELExtIF::NotifySCallEntryInfo`, `IPI_TELExtIF::NotifySCallEntryUpdate`, `IPI_TELExtIF::NotifyStartVCS`, `IPI_TELExtIF::NotifyTELDeviceListStatus`

**Receiver classes:** `IPI_TELReplyEventReceiver`, `IPI_TELRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_TELReplyEventReceiver` (2): `OnIPI_TELResponseConfirmDisconnectProfileEvent`, `OnIPI_TEL_ADBDownloadRejectStatusEvent`
    - `IPI_TELRequestEventReceiver` (1): `OnIPI_TELRequestConfirmDisconnectProfileEvent`

**Reply event classes (1):** `IPI_TELReplyEvent`

**Notify event classes (7):** `IPI_TELNotifyDirInfoEvent`, `IPI_TELNotifyDownloadStopEvent`, `IPI_TELNotifyECallEntryInfoEvent`, `IPI_TELNotifyECallEntryUpdateEvent`, `IPI_TELNotifyLineAndRoamingStatusEvent`, `IPI_TELNotifySCallEntryInfoEvent`, `IPI_TELNotifySCallEntryUpdateEvent`

???+ info "All 36 classes in TEL"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_TEL` | service/IF | 42 | 35 | 0 | 3 |
    | `IPI_TEL_ADBDownloadRejectStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_TEL_ADBDownloadStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_TEL_MasterPhoneChangeEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_TELAuthDevInfo` | support | 10 | 0 | 3 | 5 |
    | `IPI_TELAuthDevInfoObjList` | support | 17 | 0 | 0 | 5 |
    | `IPI_TELAuthDevInfoObjListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_TELConnectDeviceStatusEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_TELDeviceListStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_TELDisconnectDeviceStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_TELExtIF` | service/IF | 21 | 15 | 0 | 5 |
    | `IPI_TELExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_TELNotifyDirInfoEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_TELNotifyDownloadStopEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_TELNotifyECallEntryInfoEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_TELNotifyECallEntryUpdateEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_TELNotifyLineAndRoamingStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_TELNotifySCallEntryInfoEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_TELNotifySCallEntryUpdateEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TELReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_TELReplyEventReceiver` | receiver | 7 | 0 | 2 | 5 |
    | `IPI_TELRequestConfirmDisconnectProfileEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_TELRequestDiagCommandToTelEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_TELRequestDownloadStopEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_TELRequestECallEntryInfoEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_TELRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_TELRequestEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_TELRequestGetLineStatusEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TELRequestInOutSuspendEndEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TELRequestInOutSuspendEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TELRequestMBCallMuteResEvent` | event | 15 | 0 | 5 | 6 |
    | `IPI_TELRequestSCallEntryInfoEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TELRequestStartVCSEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TELResponseConfirmDisconnectProfileEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_TELResponseGetLineStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_TELResponseStartVCSEvent` | event | 12 | 0 | 4 | 6 |

### TELEMATICS

37 classes · 32 event classes · 83 sender fns · 1 static accessor · 2 receiver classes · 153 virtual methods · 143 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Telematics::RequestDiagCommandToTelematics`, `IPI_Telematics::SubscribeConnectWorkshopWlan`, `IPI_Telematics::SubscribeConnectivityStatus`, `IPI_Telematics::SubscribeCurrentDoIPConnection`, `IPI_Telematics::SubscribeCurrentDoIPState`, `IPI_Telematics::SubscribeCurrentInternetSource`, `IPI_Telematics::SubscribeCurrentJ2534Session`, `IPI_Telematics::SubscribeDownloadStatus`, `IPI_Telematics::SubscribeIPactivity`, `IPI_Telematics::SubscribePSIMConnectionStatus`, `IPI_Telematics::SubscribePSIMNetworkConfiguration`, `IPI_Telematics::SubscribePSIMNetworkOperatorCommand`, `IPI_Telematics::SubscribePSIMPhoneOperationMode`, `IPI_Telematics::SubscribePSIMRegisterState`, `IPI_Telematics::SubscribePSIMSendingData`, `IPI_Telematics::SubscribePSIMSignalStrength`, `IPI_Telematics::SubscribePSIMState`, `IPI_Telematics::SubscribePSIMUssd`, `IPI_Telematics::SubscribeRemoteDiagnosticInfo`, `IPI_Telematics::SubscribeRemoteDiagnosticLink`, `IPI_Telematics::SubscribeTextFromOperatorToUser`, `IPI_Telematics::SubscribeWLANAPConnDev`, `IPI_Telematics::SubscribeWLANChannelFreqInfo`, `IPI_Telematics::SubscribeWLANMode`, `IPI_Telematics::SubscribeWLANSTAConnect`, `IPI_Telematics::SubscribeWLANSTAStatus`, `IPI_Telematics::SubscribeWorkshopWlanDetected`, `IPI_Telematics::TELEMNotifyCommand`, `IPI_Telematics::TELEMSendCommand`, `IPI_Telematics::UnsubscribeConnectWorkshopWlan`, `IPI_Telematics::UnsubscribeConnectivityStatus`, `IPI_Telematics::UnsubscribeCurrentDoIPConnection`, `IPI_Telematics::UnsubscribeCurrentDoIPState`, `IPI_Telematics::UnsubscribeCurrentInternetSource`, `IPI_Telematics::UnsubscribeCurrentJ2534Session`, `IPI_Telematics::UnsubscribeDownloadStatus`, `IPI_Telematics::UnsubscribeIPactivity`, `IPI_Telematics::UnsubscribePSIMConnectionStatus`, `IPI_Telematics::UnsubscribePSIMNetworkConfiguration`, `IPI_Telematics::UnsubscribePSIMNetworkOperatorCommand`, `IPI_Telematics::UnsubscribePSIMPhoneOperationMode`, `IPI_Telematics::UnsubscribePSIMRegisterState`, `IPI_Telematics::UnsubscribePSIMSendingData`, `IPI_Telematics::UnsubscribePSIMSignalStrength`, `IPI_Telematics::UnsubscribePSIMState`, `IPI_Telematics::UnsubscribePSIMUssd`, `IPI_Telematics::UnsubscribeRemoteDiagnosticInfo`, `IPI_Telematics::UnsubscribeRemoteDiagnosticLink`, `IPI_Telematics::UnsubscribeTextFromOperatorToUser`, `IPI_Telematics::UnsubscribeWLANAPConnDev`, `IPI_Telematics::UnsubscribeWLANChannelFreqInfo`, `IPI_Telematics::UnsubscribeWLANMode`, `IPI_Telematics::UnsubscribeWLANSTAConnect`, `IPI_Telematics::UnsubscribeWLANSTAStatus`, `IPI_Telematics::UnsubscribeWorkshopWlanDetected`, `IPI_TelematicsExtIF::CommandResult`, `IPI_TelematicsExtIF::NotifyCommand`, `IPI_TelematicsExtIF::TELEMNotifyCommandConnectWorkshopWlan`, `IPI_TelematicsExtIF::TELEMNotifyCommandConnectivityStatus`, `IPI_TelematicsExtIF::TELEMNotifyCommandCurrentDoIPConnection`, `IPI_TelematicsExtIF::TELEMNotifyCommandCurrentDoIPState`, `IPI_TelematicsExtIF::TELEMNotifyCommandCurrentInternetSource`, `IPI_TelematicsExtIF::TELEMNotifyCommandCurrentJ2534Session`, `IPI_TelematicsExtIF::TELEMNotifyCommandDownloadStatus`, `IPI_TelematicsExtIF::TELEMNotifyCommandIPactivity`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMConnectionStatus`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMNetworkConfiguration`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMNetworkOperatorCommand`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMPhoneOperationMode`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMRegisterState`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMSendingData`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMSignalStrength`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMState`, `IPI_TelematicsExtIF::TELEMNotifyCommandPSIMUssd`, `IPI_TelematicsExtIF::TELEMNotifyCommandRemoteDiagnosticInfo`, `IPI_TelematicsExtIF::TELEMNotifyCommandRemoteDiagnosticLink`, `IPI_TelematicsExtIF::TELEMNotifyCommandTextFromOperatorToUser`, `IPI_TelematicsExtIF::TELEMNotifyCommandWLANAPConnDev`, `IPI_TelematicsExtIF::TELEMNotifyCommandWLANChannelFreqInfo`, `IPI_TelematicsExtIF::TELEMNotifyCommandWLANMode`, `IPI_TelematicsExtIF::TELEMNotifyCommandWLANSTAConnect`, `IPI_TelematicsExtIF::TELEMNotifyCommandWLANSTAStatus`, `IPI_TelematicsExtIF::TELEMNotifyCommandWorkshopWlanDetected`

**Receiver classes:** `IPI_TelematicsReplyEventReceiver`, `IPI_TelematicsRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_TelematicsReplyEventReceiver` (28): `OnIPI_TELEMCommandResultEvent`, `OnIPI_TELEMNotifyCommandConnectWorkshopWlanEvent`, `OnIPI_TELEMNotifyCommandConnectivityStatusEvent`, `OnIPI_TELEMNotifyCommandCurrentDoIPConnectionEvent`, `OnIPI_TELEMNotifyCommandCurrentDoIPStateEvent`, `OnIPI_TELEMNotifyCommandCurrentInternetSourceEvent`, `OnIPI_TELEMNotifyCommandCurrentJ2534SessionEvent`, `OnIPI_TELEMNotifyCommandDownloadStatusEvent`, `OnIPI_TELEMNotifyCommandEvent`, `OnIPI_TELEMNotifyCommandIPactivityEvent`, `OnIPI_TELEMNotifyCommandPSIMConnectionStatusEvent`, `OnIPI_TELEMNotifyCommandPSIMNetworkConfigurationEvent`, `OnIPI_TELEMNotifyCommandPSIMNetworkOperatorCommandEvent`, `OnIPI_TELEMNotifyCommandPSIMPhoneOperationModeEvent`, `OnIPI_TELEMNotifyCommandPSIMRegisterStateEvent`, `OnIPI_TELEMNotifyCommandPSIMSendingDataEvent`, `OnIPI_TELEMNotifyCommandPSIMSignalStrengthEvent`, `OnIPI_TELEMNotifyCommandPSIMStateEvent`, `OnIPI_TELEMNotifyCommandPSIMUssdEvent`, `OnIPI_TELEMNotifyCommandRemoteDiagnosticInfoEvent`, `OnIPI_TELEMNotifyCommandRemoteDiagnosticLinkEvent`, `OnIPI_TELEMNotifyCommandTextFromOperatorToUserEvent`, `OnIPI_TELEMNotifyCommandWLANAPConnDevEvent`, `OnIPI_TELEMNotifyCommandWLANChannelFreqInfoEvent`, `OnIPI_TELEMNotifyCommandWLANModeEvent`, `OnIPI_TELEMNotifyCommandWLANSTAConnectEvent`, `OnIPI_TELEMNotifyCommandWLANSTAStatusEvent`, `OnIPI_TELEMNotifyCommandWorkshopWlanDetectedEvent`
    - `IPI_TelematicsRequestEventReceiver` (2): `OnIPI_TELEMSendCommandEvent`, `OnIPI_TelematicsRequestDiagCommandToTelematicsEvent`

**Reply event classes (1):** `IPI_TelematicsReplyEvent`

**Notify event classes (27):** `IPI_TELEMNotifyCommandConnectWorkshopWlanEvent`, `IPI_TELEMNotifyCommandConnectivityStatusEvent`, `IPI_TELEMNotifyCommandCurrentDoIPConnectionEvent`, `IPI_TELEMNotifyCommandCurrentDoIPStateEvent`, `IPI_TELEMNotifyCommandCurrentInternetSourceEvent`, `IPI_TELEMNotifyCommandCurrentJ2534SessionEvent`, `IPI_TELEMNotifyCommandDownloadStatusEvent`, `IPI_TELEMNotifyCommandEvent`, `IPI_TELEMNotifyCommandIPactivityEvent`, `IPI_TELEMNotifyCommandPSIMConnectionStatusEvent`, `IPI_TELEMNotifyCommandPSIMNetworkConfigurationEvent`, `IPI_TELEMNotifyCommandPSIMNetworkOperatorCommandEvent`, `IPI_TELEMNotifyCommandPSIMPhoneOperationModeEvent`, `IPI_TELEMNotifyCommandPSIMRegisterStateEvent`, `IPI_TELEMNotifyCommandPSIMSendingDataEvent`, `IPI_TELEMNotifyCommandPSIMSignalStrengthEvent`, `IPI_TELEMNotifyCommandPSIMStateEvent`, `IPI_TELEMNotifyCommandPSIMUssdEvent`, `IPI_TELEMNotifyCommandRemoteDiagnosticInfoEvent`, `IPI_TELEMNotifyCommandRemoteDiagnosticLinkEvent`, `IPI_TELEMNotifyCommandTextFromOperatorToUserEvent`, `IPI_TELEMNotifyCommandWLANAPConnDevEvent`, `IPI_TELEMNotifyCommandWLANChannelFreqInfoEvent`, `IPI_TELEMNotifyCommandWLANModeEvent`, `IPI_TELEMNotifyCommandWLANSTAConnectEvent`, `IPI_TELEMNotifyCommandWLANSTAStatusEvent`, `IPI_TELEMNotifyCommandWorkshopWlanDetectedEvent`

???+ info "All 37 classes in TELEMATICS"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Telematics` | service/IF | 62 | 55 | 0 | 3 |
    | `IPI_TelematicsExtIF` | service/IF | 32 | 28 | 0 | 3 |
    | `IPI_TelematicsExtIFMsgParser` | support | 6 | 0 | 1 | 3 |
    | `IPI_TelematicsReplyEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_TelematicsReplyEventReceiver` | receiver | 31 | 0 | 28 | 3 |
    | `IPI_TelematicsRequestDiagCommandToTelematicsEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TelematicsRequestEvent` | event | 6 | 0 | 1 | 4 |
    | `IPI_TelematicsRequestEventReceiver` | receiver | 5 | 0 | 2 | 3 |
    | `IPI_TELEMCommandResultEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandConnectivityStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandConnectWorkshopWlanEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandCurrentDoIPConnectionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandCurrentDoIPStateEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandCurrentInternetSourceEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandCurrentJ2534SessionEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandDownloadStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandIPactivityEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMConnectionStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMNetworkConfigurationEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMNetworkOperatorCommandEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMPhoneOperationModeEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMRegisterStateEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMSendingDataEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMSignalStrengthEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMStateEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandPSIMUssdEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandRemoteDiagnosticInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandRemoteDiagnosticLinkEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandTextFromOperatorToUserEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandWLANAPConnDevEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandWLANChannelFreqInfoEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandWLANModeEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandWLANSTAConnectEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandWLANSTAStatusEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMNotifyCommandWorkshopWlanDetectedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_TELEMSendCommandEvent` | event | 9 | 0 | 4 | 4 |

### TOM

10 classes · 5 event classes · 5 sender fns · 0 static accessors · 2 receiver classes · 17 virtual methods · 53 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_TOM::GetInputSource`, `IPI_TOM::RequestEchoCanceler`, `IPI_TOM::RequestMicrophoneMute`, `IPI_TOM::SubscribeXXXX`, `IPI_TOM::UnsubscribeXXXX`

**Receiver classes:** `IPI_TOMReplyEventReceiver`, `IPI_TOMRequestEventReceiver`

**Reply event classes (1):** `IPI_TOMReplyEvent`

???+ info "All 10 classes in TOM"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_TOM` | service/IF | 12 | 5 | 0 | 3 |
    | `IPI_TOMExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_TOMExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_TOMGetInputSourceEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TOMReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_TOMReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_TOMRequestEchoCancelerEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_TOMRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_TOMRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_TOMRequestMicrophoneMuteEvent` | event | 11 | 0 | 5 | 6 |

### UGW

8 classes · 3 event classes · 0 sender fns · 1 static accessor · 2 receiver classes · 8 virtual methods · 41 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

**Receiver classes:** `IPI_UGWReplyEventReceiver`, `IPI_UGWRequestEventReceiver`

**Reply event classes (1):** `IPI_UGWReplyEvent`

???+ info "All 8 classes in UGW"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_UGW` | service/IF | 7 | 0 | 0 | 3 |
    | `IPI_UGWExtIF` | support | 7 | 0 | 1 | 5 |
    | `IPI_UGWExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_UGWReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_UGWReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_UGWRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_UGWRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_UGWXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### VF

21 classes · 8 event classes · 15 sender fns · 1 static accessor · 2 receiver classes · 63 virtual methods · 90 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_VF::NotifyUserProfileId`, `IPI_VF::RequestBackupRecoveryEventToVFunc`, `IPI_VF::RequestCameraViewChangeToVFunc`, `IPI_VF::RequestContryCodeChangeToVFunc`, `IPI_VF::RequestDiagCommandToVFunc`, `IPI_VF::RequestDisplayStatusChangeToVFunc`, `IPI_VF::RequestTripComputerDataEventToVFunc`, `IPI_VF::RequestYYYY`, `IPI_VF::SubscribeVCSCallState`, `IPI_VF::SubscribeXXXX`, `IPI_VF::UnsubscribeVCSCallState`, `IPI_VF::UnsubscribeXXXX`, `IPI_VFExtIF::NotifyVCSCallStateEvent`, `IPI_VFExtIF::ReplyBackupRecoveryFinEvent`, `IPI_VFExtIF::VFExternalDestinationsEvent`

**Receiver classes:** `IPI_VFReplyEventReceiver`, `IPI_VFRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_VFReplyEventReceiver` (1): `OnIPI_VFReplyBackupRecoveryFinEvent`
    - `IPI_VFRequestEventReceiver` (1): `OnIPI_NotifyUserProfileId`

**Reply event classes (2):** `IPI_VFReplyBackupRecoveryFinEvent`, `IPI_VFReplyEvent`

**Notify event classes (1):** `IPI_VFNotifyVCSCallStateEvent`

???+ info "All 21 classes in VF"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_VF` | service/IF | 19 | 12 | 0 | 3 |
    | `IPI_VF_CountryData` | support | 1 | 0 | 0 | 1 |
    | `IPI_VF_GlobalResetData` | support | 1 | 0 | 0 | 1 |
    | `IPI_VF_ResetTime` | support | 1 | 0 | 0 | 1 |
    | `IPI_VFExternalDestinationsEvent` | event | 16 | 0 | 10 | 6 |
    | `IPI_VFExtIF` | service/IF | 10 | 3 | 1 | 5 |
    | `IPI_VFExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_VFNotifyVCSCallStateEvent` | event | 12 | 0 | 6 | 6 |
    | `IPI_VFReplyBackupRecoveryFinEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_VFReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_VFReplyEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_VFRequestBackupRecoveryEventToVFunc` | support | 8 | 0 | 4 | 4 |
    | `IPI_VFRequestCameraViewChangeToVFunc` | support | 9 | 0 | 5 | 4 |
    | `IPI_VFRequestContryCodeChangeToVFunc` | support | 9 | 0 | 5 | 4 |
    | `IPI_VFRequestDiagCommandToVFuncEvent` | event | 11 | 0 | 5 | 4 |
    | `IPI_VFRequestDisplayStatusChangeToVFunc` | support | 9 | 0 | 5 | 4 |
    | `IPI_VFRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_VFRequestEventReceiver` | receiver | 6 | 0 | 1 | 5 |
    | `IPI_VFRequestTripComputerDataEventToVFunc` | support | 9 | 0 | 5 | 4 |
    | `IPI_VFRequestYYYYEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_VFXXXXUpdatedEvent` | event | 11 | 0 | 4 | 6 |

### VOICE_VR

19 classes · 7 event classes · 0 sender fns · 0 static accessors · 0 receiver classes · 69 virtual methods · 91 ctor/dtor/vftable exports.

**Sender (static) functions:** _none_

???+ info "All 19 classes in VOICE_VR"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_SpeechDataUpdateEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_SpeechDBDeleteEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_VoiceMessage` | support | 48 | 0 | 3 | 5 |
    | `IPI_VoiceOutputClient` | support | 8 | 0 | 5 | 3 |
    | `IPI_VoiceRequestData` | support | 28 | 0 | 3 | 5 |
    | `IPI_VoiceTagDeletedEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_VoiceTagGotEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_VoiceTagInfo` | support | 14 | 0 | 3 | 5 |
    | `IPI_VoiceTagRegisteredEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_VRDictionary` | support | 27 | 0 | 0 | 4 |
    | `IPI_VRDictionaryCreatedEvent` | event | 14 | 0 | 4 | 4 |
    | `IPI_VRDictionaryCreateParam` | support | 19 | 0 | 0 | 5 |
    | `IPI_VRGuidanceInfo` | support | 13 | 0 | 4 | 5 |
    | `IPI_VRItemDetail` | support | 14 | 0 | 6 | 5 |
    | `IPI_VRItemDetailGotEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_VRSyncInfo` | support | 16 | 0 | 7 | 5 |
    | `IPI_VRVoiceInfo` | support | 12 | 0 | 4 | 5 |
    | `IPI_VRWordInfo` | support | 10 | 0 | 3 | 5 |
    | `IPI_VRWordItem` | support | 11 | 0 | 3 | 5 |

### WLAN

8 classes · 3 event classes · 3 sender fns · 1 static accessor · 2 receiver classes · 8 virtual methods · 39 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_WLAN::RequestDiagCommandToWLAN`, `IPI_WLAN::SubscribeXXXX`, `IPI_WLAN::UnsubscribeXXXX`

**Receiver classes:** `IPI_WLANReplyEventReceiver`, `IPI_WLANRequestEventReceiver`

**Reply event classes (1):** `IPI_WLANReplyEvent`

???+ info "All 8 classes in WLAN"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_WLAN` | service/IF | 10 | 3 | 0 | 3 |
    | `IPI_WLANExtIF` | support | 6 | 0 | 0 | 5 |
    | `IPI_WLANExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_WLANReplyEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_WLANReplyEventReceiver` | receiver | 5 | 0 | 0 | 5 |
    | `IPI_WLANRequestDiagCommandToWLANEvent` | event | 11 | 0 | 5 | 4 |
    | `IPI_WLANRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_WLANRequestEventReceiver` | receiver | 5 | 0 | 0 | 5 |

### CORE

88 classes · 59 event classes · 54 sender fns · 1 static accessor · 2 receiver classes · 311 virtual methods · 469 ctor/dtor/vftable exports.

**Sender (static) functions:** `IPI_Unknown::AppSettingLibStatus`, `IPI_Unknown::DateTimeFomartUpdate`, `IPI_Unknown::DeleteVoiceTag`, `IPI_Unknown::DisplayModeUpdate`, `IPI_Unknown::GetVRItemDetail`, `IPI_Unknown::GetVoiceTag`, `IPI_Unknown::IXportSettings`, `IPI_Unknown::MediaAccessRestart`, `IPI_Unknown::MediaAccessStop`, `IPI_Unknown::NotifyAntiTheftStateEvent`, `IPI_Unknown::NotifyAudioVolumeAllEvent`, `IPI_Unknown::NotifyAudioVolumeOneEvent`, `IPI_Unknown::NotifyDisplayVolumeEvent`, `IPI_Unknown::NotifyEARACallEvent`, `IPI_Unknown::NotifyFreeRAM`, `IPI_Unknown::NotifyFullFeatureEvent`, `IPI_Unknown::NotifyGestureEvent`, `IPI_Unknown::NotifyIPLMStatusEvent`, `IPI_Unknown::NotifyModeStatusEvent`, `IPI_Unknown::NotifyOperationRestrictionEvent`, `IPI_Unknown::NotifyRestartMemoryResource`, `IPI_Unknown::NotifyTelematicsCommand`, `IPI_Unknown::NotifyUGMStatusEvent`, `IPI_Unknown::NotifyUserProfileFinEvent`, `IPI_Unknown::NotifyVRDictionaryCreated`, `IPI_Unknown::RegisterVoiceTag`, `IPI_Unknown::ReqStartRestartEvent`, `IPI_Unknown::RequestAppActivateEvent`, `IPI_Unknown::RequestDataBackupEvent`, `IPI_Unknown::RequestDataResetEvent`, `IPI_Unknown::RequestLanguageChange`, `IPI_Unknown::RequestReleaseMemoryResource`, `IPI_Unknown::RequestStopProcessingEvent`, `IPI_Unknown::RequestTelematicsCommand`, `IPI_Unknown::SendCommand`, `IPI_Unknown::Shutdown`, `IPI_Unknown::TimeInfoUpdate`, `IPI_Unknown::UserProfilePrepareEvent`, `IPI_Unknown::VCSStatusUpdate`, `IPI_UnknownExtIF::NotifyAppActivateFinEvent`, `IPI_UnknownExtIF::NotifyCommandResult`, `IPI_UnknownExtIF::NotifyDataResetFinEvent`, `IPI_UnknownExtIF::NotifyIXportSettingsFin`, `IPI_UnknownExtIF::NotifyLanguageChanged`, `IPI_UnknownExtIF::NotifyMediaAccessStopReady`, `IPI_UnknownExtIF::NotifyProcSharedArrayUpdated`, `IPI_UnknownExtIF::NotifyShutdownReady`, `IPI_UnknownExtIF::NotifyStopProcessingFinEvent`, `IPI_UnknownExtIF::NotifyVRItemDetailGot`, `IPI_UnknownExtIF::NotifyVoiceTagDeleted`, `IPI_UnknownExtIF::NotifyVoiceTagGot`, `IPI_UnknownExtIF::NotifyVoiceTagRegistered`, `IPI_UnknownExtIF::ReplyTelematicsCommandResult`, `IPI_UnknownExtIF::ResponseReleaseMemoryResource`

**Receiver classes:** `IPI_UnknownReplyEventReceiver`, `IPI_UnknownRequestEventReceiver`

??? info "Receiver handler slots (`OnIPI_…`)"
    - `IPI_UnknownReplyEventReceiver` (6): `OnIPI_ReplyAppActivateFinEvent`, `OnIPI_ReplyDataResetFinEvent`, `OnIPI_ReplyStopProcessingFinEvent`, `OnIPI_ReplyTelematicsCommandResultEvent`, `OnIPI_ResponseReleaseMemoryResourceEvent`, `OnIPI_VoiceTagDeletedEvent`
    - `IPI_UnknownRequestEventReceiver` (21): `OnIPI_DeleteVoiceTagEvent`, `OnIPI_NotifyAudioVolumeAllEvent`, `OnIPI_NotifyAudioVolumeOneEvent`, `OnIPI_NotifyDisplayVolumeEvent`, `OnIPI_NotifyEARACallEvent`, `OnIPI_NotifyFreeRAMEvent`, `OnIPI_NotifyFullFeatureEvent`, `OnIPI_NotifyGestureEvent`, `OnIPI_NotifyIPLMStatusEvent`, `OnIPI_NotifyRestartMemoryResourceEvent`, `OnIPI_NotifyTelematicsCommandEvent`, `OnIPI_NotifyUGMStatusEvent`, `OnIPI_NotifyUserProfileFinEvent`, `OnIPI_RequestAppActivateEvent`, `OnIPI_RequestDataBackupEvent`, `OnIPI_RequestDataResetEvent`, `OnIPI_RequestReleaseMemoryResourceEvent`, `OnIPI_RequestStopProcessingEvent`, `OnIPI_RequestTelematicsCommandEvent`, `OnIPI_UserProfilePrepareEvent`, `OnIPI_VRDictionaryCreatedEvent`

**Reply event classes (5):** `IPI_ReplyAppActivateFinEvent`, `IPI_ReplyDataResetFinEvent`, `IPI_ReplyStopProcessingFinEvent`, `IPI_ReplyTelematicsCommandResultEvent`, `IPI_UnknownReplyEvent`

**Notify event classes (19):** `IPI_NotifyAntiTheftStateEvent`, `IPI_NotifyAppSettingLibStatusEvent`, `IPI_NotifyAudioVolumeAllEvent`, `IPI_NotifyAudioVolumeOneEvent`, `IPI_NotifyDisplayVolumeEvent`, `IPI_NotifyEARACallEvent`, `IPI_NotifyFreeRAMEvent`, `IPI_NotifyFullFeatureEvent`, `IPI_NotifyGestureEvent`, `IPI_NotifyIPLMStatusEvent`, `IPI_NotifyLanguageChangedEvent`, `IPI_NotifyModeStatusEvent`, `IPI_NotifyOperationRestrictionEvent`, `IPI_NotifyRestartMemoryResourceEvent`, `IPI_NotifyTelematicsCommandEvent`, `IPI_NotifyUGMStatusEvent`, `IPI_NotifyUserProfileFinEvent`, `IPI_RegisterADBNotifyListEvent`, `IPI_UnRegisterADBNotifyListEvent`

???+ info "All 88 classes in CORE"

    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |
    |---|---|---:|---:|---:|---:|
    | `IPI_Base` | support | 9 | 0 | 2 | 3 |
    | `IPI_Core` | support | 13 | 0 | 0 | 3 |
    | `IPI_DeleteVoiceTagEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_DownloadCompStatusEvent` | event | 20 | 0 | 4 | 6 |
    | `IPI_Element` | support | 5 | 0 | 0 | 5 |
    | `IPI_ElementObjList` | support | 10 | 0 | 0 | 5 |
    | `IPI_EnableAPIX2LogChangedEvent` | event | 9 | 0 | 4 | 4 |
    | `IPI_Event` | event | 10 | 0 | 4 | 6 |
    | `IPI_ExternalInterface` | support | 23 | 0 | 6 | 4 |
    | `IPI_ExtIFBase` | support | 8 | 0 | 0 | 5 |
    | `IPI_ExtIFMsgParser` | support | 10 | 0 | 2 | 5 |
    | `IPI_GetVoiceTagEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_GetVRItemDetailEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_IXportSettingsEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_IXportSettingsFinEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_LocDiagInfo` | support | 22 | 0 | 3 | 5 |
    | `IPI_LogFile` | support | 4 | 0 | 0 | 3 |
    | `IPI_LonLat` | support | 8 | 0 | 3 | 5 |
    | `IPI_MediaAccessRestartEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_MediaAccessStopEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_MediaAccessStopReadyEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NotifyAntiTheftStateEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NotifyAppSettingLibStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_NotifyAudioVolumeAllEvent` | event | 12 | 0 | 6 | 6 |
    | `IPI_NotifyAudioVolumeOneEvent` | event | 13 | 0 | 7 | 6 |
    | `IPI_NotifyDisplayVolumeEvent` | event | 12 | 0 | 6 | 6 |
    | `IPI_NotifyEARACallEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_NotifyFreeRAMEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NotifyFullFeatureEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_NotifyGestureEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_NotifyIPLMStatusEvent` | event | 13 | 0 | 4 | 6 |
    | `IPI_NotifyLanguageChangedEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_NotifyModeStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NotifyOperationRestrictionEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_NotifyRestartMemoryResourceEvent` | event | 16 | 0 | 4 | 6 |
    | `IPI_NotifyTelematicsCommandEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_NotifyUGMStatusEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_NotifyUserProfileFinEvent` | event | 8 | 0 | 4 | 4 |
    | `IPI_NotifyUserProfileId` | support | 9 | 0 | 5 | 4 |
    | `IPI_Object` | support | 5 | 0 | 0 | 5 |
    | `IPI_Phoneme` | support | 12 | 0 | 3 | 5 |
    | `IPI_PointInfo` | support | 45 | 0 | 3 | 5 |
    | `IPI_ProcObserver` | support | 9 | 0 | 0 | 4 |
    | `IPI_ProcObserverObjList` | support | 12 | 0 | 0 | 5 |
    | `IPI_ProcObserverObjListEx` | support | 4 | 0 | 0 | 3 |
    | `IPI_ProcObserverObjListIterator` | support | 6 | 0 | 0 | 6 |
    | `IPI_ProcSharedArrayUpdatedEvent` | event | 11 | 0 | 4 | 6 |
    | `IPI_ProcSharedMemory` | support | 12 | 0 | 0 | 2 |
    | `IPI_ProcSharedMemoryList` | support | 16 | 0 | 0 | 5 |
    | `IPI_ProcSharedMemoryListIterator` | support | 8 | 0 | 0 | 7 |
    | `IPI_RegisterADBDataStatusEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_RegisterADBNotifyListEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_RegisterVoiceTagEvent` | event | 12 | 0 | 4 | 4 |
    | `IPI_RegPointTelData` | support | 8 | 0 | 3 | 5 |
    | `IPI_ReplyAppActivateFinEvent` | event | 12 | 0 | 6 | 6 |
    | `IPI_ReplyDataResetFinEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ReplyStopProcessingFinEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_ReplyTelematicsCommandResultEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_ReqStartRestartEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_RequestAppActivateEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_RequestDataBackupEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_RequestDataResetEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_RequestHiPriorityFileDeleteEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_RequestLanguageChangeEvent` | event | 10 | 0 | 4 | 4 |
    | `IPI_RequestReleaseMemoryResourceEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_RequestStopProcessingEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_RequestTelematicsCommandEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_ResponseHiPriorityFileDeleteEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_ResponseReleaseMemoryResourceEvent` | event | 15 | 0 | 4 | 6 |
    | `IPI_SendCommandEvent` | event | 11 | 0 | 5 | 6 |
    | `IPI_ShutdownEvent` | event | 12 | 0 | 5 | 6 |
    | `IPI_ShutdownReadyEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_SsDisplayModeUpdateEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_TadDateTimeFomartUpdateEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_TadTimeInfoUpdateEvent` | event | 14 | 0 | 4 | 6 |
    | `IPI_TPVoiceRequestData` | support | 9 | 0 | 3 | 5 |
    | `IPI_Unknown` | service/IF | 48 | 39 | 0 | 4 |
    | `IPI_UnknownExtIF` | service/IF | 21 | 15 | 0 | 5 |
    | `IPI_UnknownExtIFMsgParser` | support | 8 | 0 | 1 | 5 |
    | `IPI_UnknownReplyEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_UnknownReplyEventReceiver` | receiver | 11 | 0 | 6 | 5 |
    | `IPI_UnknownRequestEvent` | event | 8 | 0 | 1 | 6 |
    | `IPI_UnknownRequestEventReceiver` | receiver | 26 | 0 | 21 | 5 |
    | `IPI_UnRegisterADBDataStatusEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_UnRegisterADBNotifyListEvent` | event | 10 | 0 | 4 | 6 |
    | `IPI_UserProfilePrepareEvent` | event | 11 | 0 | 4 | 4 |
    | `IPI_VCSStatusUpdateEvent` | event | 12 | 0 | 4 | 6 |
    | `IPI_VICSHistory` | support | 14 | 0 | 3 | 5 |

## Appendix

**App-name registry** (`IPI_APLNAME_*` data exports — the module's own domain catalog): `ADB`, `AMM`, `ANDROIDAUTO`, `AV`, `AVPLAYER`, `BROWSER`, `BT`, `BTAPLAYER`, `CAMERA`, `COM`, `COMMUNICATION`, `DFT`, `DIAG`, `DIM`, `DIPO`, `DLNA`, `DOCVIEW`, `DTS`, `DTV`, `FILE_CLEANER`, `FIM`, `HMI`, `ICD`, `IPODPLAYER`, `MAPUPDATE`, `MIRRORLINK`, `MISC`, `MSG`, `NAVI`, `OTAM`, `PLAYER`, `QTARBITER`, `RADIO`, `RESOURCE_MANAGER`, `TEL`, `TELEMATICS`, `TOM`, `UGW`, `VF`, `WLAN`

**Unparsed export names:** none.

Raw mangled names are intentionally omitted everywhere a readable `Class::Method` name exists ([Legal & Ethics](../legal.md)).
