# Module report: `NSystemInfoLib.dll`

**Status:** analyzed (registry decode 2026-12-30)
**Buckets:** platform-lib — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A · Hex-Rays of the registry API + capstone extraction of the two table builders from the raw module (the IDB shows zero-filled pages over parts of this module's data — a RAMIMAGE capture gap; the raw file is intact). 2026-12-30.

## Role

The **compiled-in registry** of the NEvent bus ([NEventBaseLib](NEventBaseLib.md)): process-name↔bit assignments, device-handler name↔id assignments, and the routing catalog **`NEVENT_TBL`** — per event id the default destination process mask, the owning device handler, an *action* and an *unpacker* code. There is no runtime configuration: the tables are baked by `NEventTbl::MakeEventTable` (398 immediate stores) and `NHandlerTbl::SetEventTable` (346 byte stores) at first use of `NEventTbl`. Every process linking this DLL reads the same numbers — the bus's identity space is a **version constant of this module** [analysis].

Exported data symbols tie the layers together: `event_tbl` (`NEVENT_TBL*`) and `proc_tbl` (`const NPROC_TBL*`) are consumed directly by `NEventTransmitter::PostEvent` (see [Wire structures](NEventBaseLib.md#wire-structures)).

## Process registry (`proc_tbl` / `NEventTbl`)

Fixed array of 64-byte slots holding `WCHAR name[32]`; `GetTotalProc` scans to the first empty slot; `procBit = 1 << index`; `GetProcBit(name)` / `GetProcName(id, …)` resolve both directions (case-insensitive). Dynamic subscribers (processes not in the list) live in the **ext-info table** — `IsInUseExtInfoTbl(idx)` selects the leaner `NEventQueueExtInfo` channel variant in NEventBaseLib, and the name templates `EXTERNAL_PROC_%02d.exe` (39 slots) plus the sentinel entry at index 26 mark that boundary [analysis].

| Bit | Process |
|---:|---|
| 0 | `HMIManager.exe` |
| 1 | `TOM.exe` |
| 2 | `AMM.exe` |
| 3 | `DLNA.exe` |
| 4 | `DIMManager.exe` |
| 5 | `Player.exe` |
| 6 | `Radio.exe` |
| 7 | `QtArbiter.exe` |
| 8 | `DocView.exe` |
| 9 | `FIM.exe` |
| 10 | `Diag.exe` |
| 11 | `VehicleFunction.exe` |
| 12 | `Navi.exe` |
| 13 | `WLAN.exe` |
| 14 | `MapUpdate.exe` |
| 15 | `BT.exe` |
| 16 | `TEL.exe` |
| 17 | `Messaging.exe` |
| 18 | `ADB.exe` |
| 19 | `UGW.exe` |
| 20 | `DTS.exe` |
| 21 | `Browser.exe` |
| 22 | `CommManager.exe` |
| 23 | `Telematics.exe` |
| 24 | `OTAManager.exe` |
| 25 | `CamEvRecv.exe` |
| 26 | `NPROCESS_USE_EX_INFO_TBL` | ← sentinel: index 26+ live in the dynamic *ext-info* table
| 27 | `FileCleaner.exe` |
| 28 | `DiPO.exe` |
| 29 | `DTV.exe` |
| 30 | `Communication.exe` |
| 31 | `AndroidAuto.exe` |

## Handler registry (`NHandlerTbl`)

68-byte entries `{u32 handlerId, WCHAR name[32]}`, ids 1..49; `GetHandlerId(name)` (case-insensitive scan, −1 if absent) and `GetHandlerName(id)`. These are the **named device-handler channels hosted by [NEventWatcher](NEventWatcher.md)**; subscriber-side proxies register against the same ids. Several names carry `…ReqRcvr` twins in the string data (the request-receiver variant per [Wire structures](NEventBaseLib.md#wire-structures)) [analysis].

**1** `NBackupHandler`, **2** `NMOSTHandler`, **3** `NCarSigHandler`, **4** `NDiskHandler`, **5** `NETCHandler`, **6** `NHDDHandler`, **7** `NMonitorHandler`, **8** `NRmtCtlHandler`, **9** `NSensorHandler`, **10** `NSubCpuHandler`, **11** `NSoundHandler`, **12** `NDspHandler`, **13** `NPcmciaHandler`, **14** `NTelephoneHandler`, **15** `NInternetConnectHandler`, **16** `NTouchDataReceiveHandler`, **17** `NBeaconHandler`, **18** `NFMMHandler`, **19** `NTMCHandler`, **20** `NSystemHandler`, **21** `NDtvHandler`, **22** `NDiagHandler`, **23** `NUsbCdcAcmHandler`, **24** `NMultiBluetoothHandler`, **25** `NBtAudioHandler`, **26** `NBtObjectHandler`, **27** `NCanHandler`, **28** `NFileHandler`, **29** `NSdCardHandler`, **30** `NUsbHandler`, **31** `NUsbBasicHandler`, **32** `NUsbStorageHandler`, **33** `NDsrcHandler`, **34** `NBtSppHandler`, **35** `NBTManagerHandler`, **36** `NAudioPlayerHandler`, **37** `NAudioEncoderHandler`, **38** `NIPodHandler`, **39** `NApdHandler`, **40** `NSDAudioHandler`, **41** `NMtpHandler`, **42** `NVideoPlayerHandler`, **43** `NWlanHandler`, **44** `NIPNetworkHandler`, **45** `NHdRadioHandler`, **46** `NSiriusRadioHandler`, **47** `NMediaPlayerHandler`, **48** `NTunerHandler`, **49** `NWlanDualHandler`

## `NEVENT_TBL` — the event routing catalog

Entry stride **0x20**; decoded layout (builder stores + NEventBaseLib use-sites):

| Off | Type | Meaning |
|---:|---|---|
| 0 | u32 | default destination `procBit` mask (used by `PostEvent` when the caller names no target) |
| 4 | u8 | handler/id flag (mirrors the owner id where set) |
| 5 | u8 | **owning handler id** (`NHandlerTbl`) — the value that reaches the wire as record word `u32[1]` and indexes the receiving process's proxy table |
| 8 | u32 | secondary mask/flag field (values shaped like destination masks) |
| 16 | u32 | `GetEventAction` — action code |
| 20 | u8 | `GetUnPacker` — receiver-side reassembly selector |
| 21 / 24 / 28 | u8 / u32 / u8 | companion fields (21 mirrors the handler id) |

**Catalog extent: 124 defined event ids in 0..222** (gaps = no static routing; senders must then pass an explicit destination mask). Full extraction [analysis]:

| ID | Owner handler | Default destinations (procBit) | action | unpacker |
|---:|---|---|---:|---:|
| 0 | · | HMIManager.exe+Navi.exe | 1 | 0 |
| 1 | · | HMIManager.exe | 1 | 2 |
| 4 | NSystemHandler | HMIManager.exe+QtArbiter.exe | 129 | 2 |
| 5 | NSystemHandler | HMIManager.exe+QtArbiter.exe+Navi.exe | · | · |
| 8 | NRmtCtlHandler | TOM.exe | · | · |
| 9 | NRmtCtlHandler | · *(none — explicit mask at post)* | · | · |
| 12 | NCarSigHandler | Navi.exe | 4096 | 1 |
| 13 | NCarSigHandler | · *(none — explicit mask at post)* | · | · |
| 14 | NCarSigHandler | · *(none — explicit mask at post)* | · | · |
| 16 | NSensorHandler | Player.exe+Diag.exe+Navi.exe | 5152 | 1 |
| 17 | NSensorHandler | · *(none — explicit mask at post)* | · | · |
| 20 | NDiskHandler | HMIManager.exe+Player.exe+Radio.exe+QtArbiter.exe+DocView.exe+Diag.exe+Navi.exe+MapUpdate.exe+TEL.exe+DTS.exe+Browser.exe+CommManager.exe+FileCleaner.exe | · | · |
| 21 | NDiskHandler | · *(none — explicit mask at post)* | · | · |
| 24 | NHDDHandler | · *(none — explicit mask at post)* | · | · |
| 28 | NTunerHandler | · *(none — explicit mask at post)* | · | · |
| 29 | NTunerHandler | · *(none — explicit mask at post)* | · | · |
| 30 | NTunerHandler | · *(none — explicit mask at post)* | · | · |
| 32 | NBeaconHandler | · *(none — explicit mask at post)* | · | · |
| 33 | NBeaconHandler | Navi.exe | 4096 | 2 |
| 36 | NFMMHandler | Navi.exe | 4096 | 2 |
| 37 | NFMMHandler | Navi.exe | 4096 | 2 |
| 38 | NFMMHandler | Navi.exe | 4096 | 2 |
| 40 | NTMCHandler | Player.exe | 32 | 1 |
| 41 | NTMCHandler | · *(none — explicit mask at post)* | · | · |
| 42 | NTMCHandler | · *(none — explicit mask at post)* | · | · |
| 44 | NBtAudioHandler | TOM.exe | 327680 | 0 |
| 45 | · | TEL.exe | 327680 | 0 |
| 46 | · | TEL.exe | · | · |
| 47 | · | TEL.exe | 131072 | 0 |
| 48 | NTelephoneHandler | CommManager.exe | 4194304 | 0 |
| 49 | NTelephoneHandler | CommManager.exe | · | · |
| 50 | NTelephoneHandler | · *(none — explicit mask at post)* | · | · |
| 51 | NTelephoneHandler | · *(none — explicit mask at post)* | · | · |
| 52 | NInternetConnectHandler | · *(none — explicit mask at post)* | · | · |
| 53 | NInternetConnectHandler | · *(none — explicit mask at post)* | · | · |
| 56 | NETCHandler | · *(none — explicit mask at post)* | · | · |
| 57 | NETCHandler | · *(none — explicit mask at post)* | · | · |
| 60 | NPcmciaHandler | HMIManager.exe | · | · |
| 61 | NWlanDualHandler | · *(none — explicit mask at post)* | · | · |
| 62 | NWlanDualHandler | · *(none — explicit mask at post)* | · | · |
| 64 | NBackupHandler | FIM.exe | · | · |
| 65 | · | · *(none — explicit mask at post)* | · | · |
| 68 | NSoundHandler | · *(none — explicit mask at post)* | · | · |
| 69 | NSoundHandler | · *(none — explicit mask at post)* | · | · |
| 70 | NSoundHandler | · *(none — explicit mask at post)* | · | · |
| 72 | NMonitorHandler | FIM.exe+Diag.exe+Navi.exe+BT.exe | · | · |
| 73 | NMonitorHandler | · *(none — explicit mask at post)* | · | · |
| 74 | NMonitorHandler | · *(none — explicit mask at post)* | · | · |
| 76 | NDiagHandler | HMIManager.exe+AMM.exe+DIMManager.exe+Player.exe+Radio.exe+QtArbiter.exe+FIM.exe+Diag.exe+VehicleFunction.exe+Navi.exe+MapUpdate.exe+BT.exe+TEL.exe+Messaging.exe+UGW.exe+Browser.exe+CommManager.exe+DiPO.exe+DTV.exe+AndroidAuto.exe | · | · |
| 80 | NSubCpuHandler | · *(none — explicit mask at post)* | · | · |
| 84 | NBluetoothHandler | MapUpdate.exe | 538187361 | 1 |
| 85 | NBluetoothHandler | · *(none — explicit mask at post)* | · | · |
| 88 | NFileHandler | HMIManager.exe+Navi.exe | 4097 | 2 |
| 92 | NMOSTHandler | HMIManager.exe+Player.exe+FIM.exe+Diag.exe+Navi.exe+ADB.exe+DTS.exe+Browser.exe+AndroidAuto.exe | · | · |
| 96 | NUsbHandler | · *(none — explicit mask at post)* | · | · |
| 100 | NMultiBluetoothHandler | Player.exe | · | · |
| 101 | NMultiBluetoothHandler | · *(none — explicit mask at post)* | · | · |
| 104 | NBtAudioHandler | ADB.exe | · | · |
| 108 | NBtObjectHandler | HMIManager.exe+Player.exe+Diag.exe+Navi.exe+ADB.exe+DTS.exe+Browser.exe | · | · |
| 112 | NSdCardHandler | · *(none — explicit mask at post)* | · | · |
| 116 | NCanHandler | · *(none — explicit mask at post)* | · | · |
| 120 | NDsrcHandler | BT.exe | · | · |
| 121 | NDsrcHandler | · *(none — explicit mask at post)* | · | · |
| 122 | NDsrcHandler | · *(none — explicit mask at post)* | · | · |
| 123 | NDsrcHandler | · *(none — explicit mask at post)* | · | · |
| 124 | NBtSppHandler | WLAN.exe+BT.exe | 32768 | 0 |
| 125 | · | Player.exe+WLAN.exe+BT.exe | · | · |
| 128 | NBTManagerHandler | DLNA.exe+Player.exe+NPROCESS_USE_EX_INFO_TBL | 67108904 | 1 |
| 129 | NBTManagerHandler | NPROCESS_USE_EX_INFO_TBL | · | · |
| 132 | NAudioPlayerHandler | · *(none — explicit mask at post)* | · | · |
| 135 | · | · *(none — explicit mask at post)* | · | · |
| 136 | NAudioEncoderHandler | Player.exe | 32 | 1 |
| 137 | NIPodHandler | Player.exe | 1 | 1 |
| 138 | · | Player.exe | 32 | 1 |
| 139 | · | Player.exe | 32 | 1 |
| 140 | NIPodHandler | · *(none — explicit mask at post)* | · | · |
| 141 | NIPodHandler | · *(none — explicit mask at post)* | · | · |
| 142 | NIPodHandler | · *(none — explicit mask at post)* | 1 | 1 |
| 143 | NIPodHandler | HMIManager.exe | 268435456 | 1 |
| 144 | NSDAudioHandler | · *(none — explicit mask at post)* | · | · |
| 145 | NSDAudioHandler | · *(none — explicit mask at post)* | · | · |
| 146 | NIPodHandler | · *(none — explicit mask at post)* | · | · |
| 147 | NIPodHandler | · *(none — explicit mask at post)* | · | · |
| 148 | NDtvHandler | HMIManager.exe | 4096 | 1 |
| 149 | · | Navi.exe | 32 | 1 |
| 150 | · | · *(none — explicit mask at post)* | 32 | 1 |
| 151 | · | Player.exe | · | · |
| 152 | NIPodHandler | Player.exe | 32 | 1 |
| 153 | NIPodHandler | Player.exe | 32 | 1 |
| 154 | NIPodHandler | Player.exe | 32 | 1 |
| 155 | NIPodHandler | Player.exe | 32 | 1 |
| 156 | NMtpHandler | TOM.exe+Player.exe+Navi.exe | · | · |
| 157 | NMtpHandler | · *(none — explicit mask at post)* | · | · |
| 158 | NMtpHandler | DiPO.exe | · | · |
| 159 | NMtpHandler | DiPO.exe | 268435456 | 1 |
| 160 | NMtpHandler | DLNA.exe+Player.exe | 40 | 1 |
| 161 | · | Player.exe | · | · |
| 162 | NIPodHandler | · *(none — explicit mask at post)* | · | · |
| 163 | NIPodHandler | · *(none — explicit mask at post)* | · | · |
| 164 | NVideoPlayerHandler | · *(none — explicit mask at post)* | · | · |
| 165 | NVideoPlayerHandler | · *(none — explicit mask at post)* | · | · |
| 188 | · | HMIManager.exe+Player.exe+Diag.exe+Navi.exe+AndroidAuto.exe | 2147483649 | 1 |
| 192 | NUsbBasicHandler | HMIManager.exe+Player.exe+FIM.exe+Diag.exe+Navi.exe+ADB.exe+DTS.exe+Browser.exe+AndroidAuto.exe | · | · |
| 196 | NUsbStorageHandler | · *(none — explicit mask at post)* | · | · |
| 200 | NWlanHandler | HMIManager.exe | 4194304 | 1 |
| 201 | NWlanHandler | · *(none — explicit mask at post)* | · | · |
| 202 | NWlanHandler | · *(none — explicit mask at post)* | · | · |
| 203 | NWlanHandler | · *(none — explicit mask at post)* | · | · |
| 204 | NIPNetworkHandler | · *(none — explicit mask at post)* | · | · |
| 208 | NHdRadioHandler | Radio.exe | 64 | 1 |
| 209 | NHdRadioHandler | Radio.exe | 1088 | 1 |
| 210 | · | Radio.exe+Navi.exe | 64 | 1 |
| 211 | · | Radio.exe | 64 | 1 |
| 212 | NSiriusRadioHandler | Radio.exe | 64 | 1 |
| 213 | NSiriusRadioHandler | Navi.exe | 4096 | 1 |
| 214 | NSiriusRadioHandler | Navi.exe | 4096 | 1 |
| 215 | NSiriusRadioHandler | Radio.exe | 1 | 1 |
| 216 | NSiriusRadioHandler | Radio.exe+Navi.exe | 64 | 1 |
| 217 | NSiriusRadioHandler | · *(none — explicit mask at post)* | · | · |
| 218 | NSiriusRadioHandler | · *(none — explicit mask at post)* | · | · |
| 219 | NSiriusRadioHandler | · *(none — explicit mask at post)* | · | · |
| 220 | NSiriusRadioHandler | · *(none — explicit mask at post)* | · | · |
| 221 | NMediaPlayerHandler | · *(none — explicit mask at post)* | · | · |
| 222 | NMediaPlayerHandler | · *(none — explicit mask at post)* | · | · |

Two observations that matter across the wiki [analysis]:

- **The sub-CPU vehicle-signal plane is a single event id: 80** (`NSubCpuHandler`, no static destination — subscribers such as `VehicleFunction` are addressed by explicit proc-bit masks). Per-message identity lives in the 28-byte wire header (`NDeviceLib`'s `NSubCpuCmdEvent`, see [NDeviceLib § Sub-CPU message framing](NDeviceLib.md#sub-cpu-message-framing-2026-12-30)); it is **not** the 4-hex-digit id space of the [community message table](../vehicle-data.md#community-message-table), which describes the header/CAN plane. Joining the two planes is a runtime question (OQ 3).
- Fan-out shapes read like documentation on their own: id 20 is a media/disk event with a 13-process mask (`NDiskHandler`); ids 12–14 are `NCarSigHandler` car-signal events (id 12 statically routed to Navi); id 0 — no owner handler — goes to HMIManager+Navi.

## Homebrew notes

- This module is the Rosetta stone for bus programming: subscription masks (process bits), channel names (handler ids) and event ids all come from here, and none of it is access-controlled — anyone can post any id; only the default *destinations* are policy, and senders may override them.
- A homebrew subscriber process joins as an **ext-info dynamic process** (the `EXTERNAL_PROC_%02d` domain); the registration call is `NProcessManager::RegisterCurrentProcess` (NStandardLib) — runtime behaviour (slot allocation, `RegisterProcSanityCheck` watchdog) still runtime territory.

## Open questions

1. Semantics of the `action` (u32) and `unpacker` (u8) fields — consumers sit in NEventBaseLib's dispatch/receive paths; the unpacker must resolve to per-event reconstruction registered subscriber-side.
2. The header-id ↔ VF handler-class join inside `VehicleFunction` (`SubCPUCmd*Handler` family) — next pass on VF.
3. Ext-info runtime registration flow: who hands a dynamic process its bit, and the `IsInUseExtInfoTbl` switch behavior at the channel layer.

## Evidence log

- 2026-12-30 — registry decoded: 32 process slots + 39 `EXTERNAL_PROC_%02d.exe` templates + sentinel 26; 49 handler ids; `NEVENT_TBL` entry layout; 124-entry routing catalog extracted mechanically from `MakeEventTable`/`SetEventTable` via capstone (local: `ihu-dump-analysis/phaseA/nevent_catalog_extract.py` → `nevent_catalog.csv`). Captured 398/398 + 346/346 stores, zero value-lost. RAMIMAGE IDB zero-page caveat recorded (raw-file extraction).
