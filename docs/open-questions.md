# Open Questions

The tracked research backlog. Rules: one line = one question; link the page it belongs to; add the cheapest decisive test; mark **runtime** for anything needing the car or the bench. Resolve by PR: answer on the subsystem page, then **compress the entry into the collapsed Resolved block at the bottom** (one line: number · date · one-clause answer → link). Entries with open residuals stay in their section with **Remaining:** first. Never delete — resolved lines are the re-derivation tripwires.

## Vehicle data (W3)

2. **Remaining:** the 1,299 computed-index/multi-field APS accessors (profile arrays, strings) — recover by region-dump correlation (same runtime trip). Settled: 1,130/2,429 accessor offsets recovered statically → generated [APS field layout](modules/aps-layout.md).
3. **Remaining:** confirm the table's 4-hex IDs ↔ the sub-CPU header dwords consumers see (the NEvent bus carries all sub-CPU messages under a single event id 80 — the planes are distinct, so 1:1 with 'NEvent EventIDs' is the wrong question now; check header dword ↔ table id on one trip); decode the table's unnamed IDs; SH-side (VCPU→SH) encoding (→ 6d-b). Settled 2026-12-29 by the community table: 224 IDs + layouts, 88 live-observed, cross-verified 161/208 **by name** against `VehicleFunction.exe` RTTI (the 4-hex id bytes occur nowhere in the binary — plane distinction above) → [message table](vehicle-data.md#community-message-table).
48. **Side B is a different build and is under-documented.** This dump ships two installs: side A (`RAMIMAGE`+`p2`, PE 2019-02-07, `NDeviceLib` 9,449, `NEventWatcher` 30) vs side B (`RAMIMAGE2`+`p3`, PE 2020-01-27, `NDeviceLib` 9,497, `NEventWatcher` 33) - spot-checked on 4 modules + a full app-bank hash diff (1,244/1,295 identical) only. Needed: full side-B export census + def-kit decision (keep publishing side A, or publish the intersection?); which side the live unit boots (runtime, trip); the role of p1's `PartNumber3.bin` (`3244xxxx`/`3247xxxx` band) → [IHU Generations §three-build timeline](ihu-generations.md#the-three-build-name-plane-timeline-2027-01-01).
3b. VIN delivery path: `VehicleIdentificationNumber` VF handler has no message-table row, yet VF writes `SetVINCurrent` — which message/boot exchange carries VIN? IDA pass on the handler + watch unnamed IDs at first boot.
4. Odometer/distance travel: any app-facing surface?
5. Can RPM really be found in an ICCom raw buffer? *(bench experiment via PhysicalMemory mapping — fragile, documentation only)*

## IPC & buses (W2)

6. **Remaining:** ICCom message-ID space — **M-CPU half RESOLVED 2026-12-30**: the bus plane is a compiled-in registry (124 routed event ids, 32 process bits, 49 handler ids — [NSystemInfoLib](modules/NSystemInfoLib.md)) and every sub-CPU message shares event id 80 with the per-message id in its 28-byte header ([NDeviceLib](modules/NDeviceLib.md#sub-cpu-message-framing-2026-12-30)). Remaining: SH-core side → 6d-b. Settled: ICCom = RTDS **CpuCom** kernel device **`CPM1:`** (`cpucom.dll`; needs SH-core firmware pre-loaded), buffers via `MEM0:`/`MmngrDrv.dll` (IPMMU), ioctls `{1=SEND, 2=RECEIVE, 5=MEMALLOC}`, reply event `EVENT_NAME_<procId>`, payload ≤2020 B → reports [cpucom](modules/cpucom.md)/[MmngrDrv](modules/MmngrDrv.md)/[iccom_if](modules/iccom_if.md)/[SharedMem](modules/SharedMem.md)/[shm](modules/shm.md).
7. **Remaining:** live channel/region names (runtime enumeration via a native test app). Settled: L2/L3 mechanisms — `NProcSharedMemory` = named `CreateFileMappingW` + 4-byte size header (no ACL); bus = `NEventQueue` + `RegisterProcBit` bitmask + `NProcMsgForwarder/Receiver` named pipes; **record wire layout 2026-12-30** (record `[u32 eventId][u32 dstSlot][payload]`, ring `[1B spare][u32 len][payload]` + cursor quirk + `EventModify(h,3)`, funcId 0–4, `NMSG_MEM/SYNC/WAIT_%s` trio, `NLARGE_SIZE_EVENT_MEM_%d` large-event spill) → [NEventBaseLib](modules/NEventBaseLib.md#wire-structures).
8. Auto-generate per-domain IPI event tables from `IPILib.dll` exports. *(→ generated page `modules/ipi-event-catalog.md`)*
9. Which processes subscribe to which IPI domains (import graph → static; confirm runtime). *(→ static half: `modules/import-graph.md`)*
9d. **Remaining (runtime):** payload-to-lane mapping; probe-trip handle snapshot. Settled (static): the device opens live in the *consumer* — `NEventWatcher.exe`'s `NSubCpuHandlerSPA` opens `SUB1:`(+`I2CCMDRCVEVNT`)/`SUB2:`(+`USBCMDRCVEVNT`)/`IPC1:` + LVDS thread; `SUB2:`↔`SUBCPU_SCIF` (`Prefix=SUB`, `Index=2`); `NSUBCPU_RCV_EVENT_NAME_2` = W3's `EVENT_NAME_2` → [NEventWatcher](modules/NEventWatcher.md).

## Registry & drivers (new from W2 — doctrine changed)

6d. **Remaining:** (a) SH.bin header/container format spec + which pre-kernel stage loads which bank; (b) full SH-4 RE — the VCPU→SH **35-byte message table** incl. RPM at bytes 5–6 LE ÷2 (community-measured vs OBD ±2 RPM, 912 samples) — would unlock the message-ID question; (d) SH→M-CPU IPI relay catalog (which scalars actually cross over). Settled: `SH.bin` = the **SH-4 firmware image banks in the eMMC tail** at `0x166000000`/`0x167000000` (LE-mode SH-4, base `0x80080000`, entry `0x8008010c`; `cpucom.dll` only checks handshake register phys `0xFFEF0040`=`0xE8080000` — staging is pre-kernel; no file named `SH.BIN` exists in the capture); the `FGHD` container at `0x168000000` = SH-core **sound bank** (58 × 16-bit stereo PCM @48 kHz clips, `FGFT` footer per-unit, **no car data**); the past-container "~7 MiB cluster" = **ANC variant table** at `0x16C000000` (48 × 128 KiB `"Vi"`+odd-byte slots, variant name `+0x62`, production part stamp `+0x4A` slot 0 = cross-anchor to the community car's OBD-reported part; the community unit is **IHU 3.0** — tail layout is cross-generation) → [hardware & storage](hardware-storage.md).
6f. **Remaining:** `boot.hv`/`user.hv` + non-`Drivers` subtrees not yet walked (the tool already generalizes). Settled → 6e (resolved block).

## Storage / boot (W1 follow-ups)

10. `\SD`/`\SD2`/`\HDD2`/`\HDD3` ↔ MBR partition mapping.
12. Do `NAVI`/`SHCORE`/`APPIMAGE*` NAND regions use the same 0x400000 slot framing?
13. Recovery entry procedure (NOR boot selector mechanics).
14. Dump `UI_WLAN_SECURE` + remaining NOR areas via key walk.
15. **Remaining:** live BVNC read *(runtime)*; 3.0/3.1 GPU identity → OQ31 / [IHU Generations](ihu-generations.md). Settled (3.2, W6): GPU = PowerVR **Rogue (RGX)** — `DDI_RGX.dll` Renesas IMG DDK `1.2.WINEC7@2829345` with embedded RGX firmware; `SGX` libraries and GLES 1.x modules **0×**; user-mode `libGLESv2.dll` is **OpenGL ES 3.0** → [media & graphics §GPU identity](media-graphics.md#gpu-identity-closes-oq15).

## Cluster / DIM (opened 2026-12-29, deep-dive W4)

32. DIM zone channel *(runtime half)* — **static answer 2026-12-30: DIMManager authenticates no one** (FDB queues payload-only/ACL-free; SubCpu + IPI DIM-diag edges filter by opcode/state, not identity; gates are `CONNECT_STATE` + the ignition-register check; `FingerPrint` is HMIManager-side vocabulary, not in DIMManager). Remaining runtime: (a) HMIManager-side checks on FDB *clients* posting zone items; (b) whether the DIM ECU (TCP `198.18.24.1:50000`) accepts content from arbitrary car-net peers → [DIMManager](modules/DIMManager.md)
33. FullAppScreen video transport (how projected content reaches the APIX2 serializer) — capture with `EnableAPIX2Log`. *Refined 2026-12-29 (W5):* the AA app itself sends the cluster only **media metadata** (`NOTIFY_DIM_MEDIA_INFO_UPDATE_EVENT`) — if cluster video exists it is composed HMIManager/DIMManager-side, not by AA ([AndroidAuto report](modules/AndroidAuto.md)) → [media & graphics](media-graphics.md#cluster-display-link-apix2-added-2026-12-29)
39. AA accessory-credential blobs (`[type=privKey]`/clientCert/rootCert AES blobs in `AndroidAuto.exe`) — per-unit unique or identical across all IHUs? Decides whether one extracted credential set serves the whole community or only our dump (compare a second capture; do not publish key material) → [AndroidAuto](modules/AndroidAuto.md#certification-auth-model)
34. DIM ECU side: gauge-layout customization storage + DIM firmware reachability (the DIM sends diag commands itself — `IPI_DiagReplyDiagCommandFromDIMEvent`; UDS path?) — W7 cross-tie.
35. `DIMManager.exe` deep pass (W4): `WS2` usage, zone wire format from `.csc` templates, keepalive/session state machine.

47. **`.symb` cluster theme — write path + editor tooling** *(editor: bench; write path: car eval needed)*. Container fully decoded 2026-12-30 — slot table / blob descriptor / pixel kinds / RLE codecs / repack invariants (no checksums), byte-exact unpack + RGBA previews + in-memory resplice on all six archives → [DIMManager report](modules/DIMManager.md#symb-archive-format-fully-decoded). Remaining: homebrew **write lane** to the app-bank FATs (p2/p3) — theme re-read from user-writable storage. *MapUpdate channel evaluated 2026-12-30: not the theme transport (targets the map volume via \HDD5 staging + sha256 manifest, gated only by IPI permission handshakes) — but it proves the \HDD volumes are ordinary RW-flagged FAT mounts and hands over the OEM installer pattern ([MapUpdate report](modules/MapUpdate.md#verdict-for-the-theme-pack-question-oq-47)). Remaining gate: runtime mount state of the app-bank volume + DIM re-read timing (car).*

## App platform (W4)

18. IVIExtension widget-state handshake beyond existing docs.

## Connectivity (W5)

19. **Remaining:** AP-on from a Qt app via bus-only calls *(runtime)*. Settled: bus route `IPI_WLAN` request → `WLAN.exe` sequencer → TEM (radio TEM-hosted, no local stack); gates are app-level only (APS `GetWiFiFunctionalityControl`/band, `Wlan Access Right Pin Code`, reject-loop reconnect params) → [Connectivity §WLAN](connectivity.md#wlan).
20. **Remaining:** ACL enforcement beyond the sanctioned `IPI_BT` request/event surface *(runtime)*. Settled: surface = `IPI_BT` request set (pairing/PBAP/MAP/AVP/talking-mode/interference) + `NBT*` events; data links via CommManager `RequestDataProfileConnect@IPI_BT` (DUN/PAN); direct `BTAPI4` shares the single stack instance ([NEventWatcher](modules/NEventWatcher.md#homebrew-notes)) → [Connectivity §Bluetooth](connectivity.md#bluetooth).
21. **Remaining (runtime/bench):** non-CarPlay function-mode flip (→ OQ40); ECM-dongle enumeration. Settled (static, W5+W6): both directions provisioned — host class drivers (`usbecm`/`usbncm`/`usbacm_rndis`, `DeviceArrayIndex=2`) + CDC-NCM **gadget** (`ufncdcncm.dll`, `FNCM1:`, `FNCMVA1`; `HsUsbFnInterruptEvent` = optional registry name, unset in all factory hives) → [Connectivity §USB networking](connectivity.md#usb-networking); the flip = `IOCTL_URS_SWITCH_CONTROLLER_TO_FUNCTION` on `URS1:`, production consumers only `usbehid.dll` (CarPlay-gated) + `ufnipod.dll` → [USB stack](usb-stack.md).
22. **Remaining:** dump the NOR area first *(runtime/dump → OQ14)*. Settled: workshop WLAN chain narrowed to APS `GetWLANWorkshopMode`/`GetDACMode` + PIN gate (`OnRequestWlanAccessRightPinCode`) + TEM events `WorkshopWlanDetected`/`ConnectWorkshopWlan` + `UI_WLAN_SECURE` reference in `WLAN.exe` → [Connectivity §WLAN](connectivity.md#wlan).
23. **Remaining:** `\UH*` volume *numbering* with multiple volumes *(runtime)* — pad + hub + stick coexistence answered 2026-12-30 (with the sensus-gamepad client) → [USB stack §Gamepad lane](usb-stack.md#gamepad-lane-the-loadclients-extension-in-practice-2026-12-30); feeds OQ42.
36. Bonjour reachability: how do M-CPU `_airplay._tcp`-class advertisements (mdns.exe 1.0d1) surface to phones on the VCM/TEM-hosted AP; which interface(s) does mdns bind *(runtime capture during wireless CarPlay)* → [Connectivity](connectivity.md#discovery)
37. WFP client interaction: CommManager (70 `CommFW` filters, callout+sublayer) vs NEventWatcher (provider contexts) — live per-interface filter dump *(runtime; pairs with the bfe/fwpuclnt static verdict)* → [Connectivity](connectivity.md#firewall-reality)
38. TEM UDP protocol: map `IPCommandBus.ini` opcodes (0x0104…0x0B05) to the 86 `Telem_*Cmd` classes — static pass on the `Telem_AbstructCmd` codec → [Connectivity](connectivity.md#telematics)

## USB stack (new from W6)

40. Who flips the port for a **non-CarPlay** function session? The NCM gadget has no `URS1:` consumer — production flip is CarPlay/iPhone-triggered (`usbehid.dll`/`ufnipod.dll`); candidates for other sessions: service tooling, workshop flow, or piggy-backing. Test: log `CreateFile("URS1:")` + `IOCTL_URS_*` during iPhone/CarPlay attach and a workshop session *(runtime)* → [USB stack](usb-stack.md).

42. `\UH` numbering semantics (`UH10…UH90` two-digit roots) + which code performs the mount given `AutoMount=0` on the USB profile *(runtime trace, one stick)* → [USB stack §storage](usb-stack.md#storage-mounts-uh-naming-no-autoplay).
43. Accessory identities: what physical devices are `0x06D3:0x6010` (ODPClass/`VUC_*`) and `0x0424:0x2510` (flexconnect/`URS2:`) — dock interface box / SMSC hub on the console? Determines real port map + hub power budget *(bench + photos)* → [USB stack](usb-stack.md).

## Media (W6)

24. **Remaining:** which channel carries the owner→peer physical-address handoff ([GraphicsLib OQ1](modules/GraphicsLib.md#open-questions)). Settled: UGM = **live RGX-heap allocations** (GraphicsLib export `?Alloc@NUGM@@QAA?AURGX_Memory@@KH@Z`), owners publish the physical address (`MapRegisterOnSharedMemory(<owner> UGM)`), peers map it through the unauthenticated PhysicalMemory driver; no ROM constants (`UGM` count in `default.hv`: 0) → [GraphicsLib report](modules/GraphicsLib.md).
25. **Remaining:** `CMU1:` provider (OAL?), SH-side view-mode numbering *(runtime)*. Settled (W6): rear-view is a **hardware fast path** — `MON.dll` flips the display input CI/DI→Camera (lazily activating FDPM/VSPM, cold-start capable), `CamEvRecv.exe` is a shift/direction/speed state machine sharing `CAMRev_Cmd_Mem` with HMIManager; **pixels never reach user space**, only mode events → [media & graphics §Camera](media-graphics.md#camera-rear-view-closes-most-of-oq25).

## Diagnostics / security (W7)

29. Kernel secure-boot status (needs first-stage material — likely blocked).
30. `\SD2\APL` load-time signature verification: no user-mode evidence found — no install/load path in 1,167 parsed PEs cryptographically verifies code ([store chain verdict](store-install-chain.md#signature-verdict-proven-negative-within-dump-reach)); first-stage/OAL state stays excluded from the claim. Boot-chain material hunt continues as the only way to close it.
44. Diag workshop transport details: EtherCtrl/serial lane **ports + frame format** (named sync objects `DIAG_CLINET_SYNC_OBJECT_{EVENT,HU,SERIAL}_LOG_SND`, tool IP `198.18.34.1`, `accept()` present; ports runtime-assigned) — listen during a workshop session → [Diag.md](modules/Diag.md).
45. Where K2L `Security Unlock` terminates (edge node/VCM vs VCPU/SH-core) + live round-trip of a homebrew-posted `22EEB0` (response + telop observation). **Do not publish seed/key material.** → [Diag.md §UDS lane](modules/Diag.md#uds-lane-answers-oq26).
46. `SECURITY.DEF`/`MENU.CDI` provenance: which workshop tool writes them, `[AUTOMENU]` trigger, `[VEBJOBS]` job semantics (grammar closed 2026-12-29 → [Diag.md §menu-file parser](modules/Diag.md#menu-file-parser-closes-oq1-as-far-as-static-allows)); plus `DTC_list.txt` runtime provisioning and one sensor-record file artifact → [Diag.md OQ3/5/6](modules/Diag.md#open-questions).

## Meta

31. Version-drift policy: acquire a second firmware version and diff banks? (community ihu-emmc-dump captures from other cars make this feasible.) Cross-generation view (3.0/3.1 vs 3.2 deltas + detection recipe) is now tracked on its own page → [IHU Generations](ihu-generations.md); a 3.0/3.1 dump would feed both. **First cross-build measurement 2026-12-31** (credit daifuku-labs, issue #3): a 3.2 JP bench with two OS images (2020-01-27 inactive + 2021-09-08, likely dealer update) diffed IPILib/NDeviceLib export names against our regenerated defs - cross-build drift now quantified on the name plane - **corrected 2027-01-01 to a pure time axis** (Feb-2019 → May-2020 → Sep-2021; the market-branch reading retracted; this dump's own two banks straddle the first step: side A `RAMIMAGE` NDeviceLib 9,449, side B `RAMIMAGE2` 9,497) - see OQ48. Sibling builds identical in names; +47 `IPI_CamEvRecv` KR camera; +52 EA-session / -4 `NotInstApliSetting` → [§3.2 cross-build drift](ihu-generations.md#32-cross-build-drift-2026-12-31-community-bench-cross-check). **First non-3.2 hardware data 2026-12-31** (credit rolandwunderlich, issue #4): a live 3.1 read reports the same quad-A15 R-Car H2 / 2,076 MB / build 2824 / Rogue stack (different build) → [§3.1 field report](ihu-generations.md#ihu-31-field-report-2026-12-31); a filesystem dump of either older generation remains the gap.

## Resolved (archive)

Collapsed one-liners — the full answers live on the linked pages.

??? success "Resolved (13)"
    1 · 2026-12-29 · live fuel level does not exist on the IHU — `AE99 FuelLevelIndication` is a flag, not a level; range proxy `B38E DistanceToEmpty` → [vehicle data](vehicle-data.md#community-message-table)
    6e · 2026-12-28 · `tools/hive_strings.py` does a full structural WEC7 hive walk (key tag `0xC000`, value tag `0xD000`), 106 driver entries + class-driver location → [driver registry](modules/driver-registry.md)
    9b · 2026-12-29 · APL partition fully inventoried (34 EXEs + Qt5 runtime, sha256'd) + mystery verdicts (`ADB`=Address-Book DB, `TOM`=Tiny Output Manager/Resona DSP, `DiPO`=Apple MFi mirroring, `customizedMalloc`=WebKit-family shim) → [APL import map](modules/apl-imports.md)
    9c · 2026-12-28 · `shm.dll` = registered built-in driver `SHM` — loaded by `device.exe` at boot, not by an app
    9e · 2026-12-28 · `NEventWatcher.exe` = the M-CPU device-handler host monolith (~25 stream devices, sole `BTAPI4` client, WFP owner, the media engine; `CPMS:` myth-busted; WLAN misattribution corrected) → [report](modules/NEventWatcher.md)
    11 · 2026-12-29 · the SWDL/eMMC writer is `Diag.exe UISwdl_OTA` (`WriteBin_SDMemory`, `DSK0:/DSK2:`) under `OTAManager.exe` arbitration; workshop UDS relays via `UGW.exe` → [store chain](store-install-chain.md)
    16 · 2026-12-29 · QtArbiter validates declared version/format only — **no code-signature check anywhere in it**; `InstallDataValidationLib` callers = recovery `Diag.exe` + OTAManager trash cleanup, `StartValidation` zero callers → [QtArbiter report](modules/QtArbiter.md#no-signature-check)
    16b · 2026-12-29 · FDB client whitelist = exactly **25** names (community "~35" corrected) → [ipc-buses](ipc-buses.md#hmi-fdb-lane)
    17 · 2026-12-29 · no store client in ROM (`SPAppstore` 0×) — the store arrives *as* a deploy-VBF; OTA lane = WSCF/WinINet with `MSG_CONFIG.ini` `ssl=0` on every service → [store chain](store-install-chain.md)
    26 · 2026-12-29 · any process can post `IPI_DiagUdsEvent`/`RequestUds` (no ACL, no caller check); scope = IHU virtual ECU (~290 handlers) + 14-domain fan-out; download lane recovery-bank-only; 0x27 not in userland (→ OQ45) → [Diag §UDS lane](modules/Diag.md#uds-lane-answers-oq26)
    27 · 2026-12-29 · service history = per-event odometer×service-code octets `ct1–ct8` + `routing_delay_timer` in the NVM backup-area (`NBP_*`) store (item name → Diag OQ4) → [Diag](modules/Diag.md#service-history-answers-oq27)
    28 · 2026-12-29 · sensor record = UDS routine `31 01/02 DC0C` → Diag commands Navi to snapshot gyro/GPS to a tool-supplied path on the `NSensor*` fabric (format → Diag OQ6) → [Diag](modules/Diag.md#sensor-record-answers-oq28)
    41 · 2026-12-30 · runtime-registered custom USB client works in-car — sensus-gamepad's `LoadClients` registration drives wired Xbox One pads (incl. via hub with a stick attached); direct class-3 leg mooted → [USB stack §Gamepad lane](usb-stack.md#gamepad-lane-the-loadclients-extension-in-practice-2026-12-30)
