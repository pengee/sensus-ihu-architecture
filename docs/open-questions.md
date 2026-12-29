# Open Questions

The tracked research backlog. Rules: one line = one question; link the page it belongs to; add the cheapest decisive test; mark **runtime** for anything needing the car or the bench. Resolve by PR: answer on the subsystem page, strike here with date.

## Vehicle data (W3)

1. **RESOLVED 2026-12-29:** live fuel level does not exist on the IHU — no APS field (setter census) and `AE99 FuelLevelIndication` is a flag, "NOT a level", per the community message table ([§5](vehicle-data.md#community-message-table)). Proxy: `B38E DistanceToEmpty` (range).
2. **PARTIAL 2026-12-28 (W3):** APS layouts — 1,118/2,429 accessor offsets recovered statically → generated [APS field layout](modules/aps-layout.md). **Remaining:** the 1,311 computed-index/multi-field accessors (profile arrays, strings) — recover by region dump correlation (same runtime trip).
3. Message-ID catalog — **largely resolved 2026-12-29 by community:** [ihu32-messages.csv](vehicle-data.md#community-message-table) (224 IDs + layouts, 88 live-observed) cross-verified against `VehicleFunction.exe` (161/208 verbatim; misses all other-receiver rows). **Remaining:** confirm IDs == `NSubCpuEvent` EventIDs 1:1 (runtime logger, one trip); decode the table's unnamed IDs; SH-side (VCPU→SH) encoding still open (6d follow-ons).
3b. VIN delivery path: `VehicleIdentificationNumber` VF handler has no message-table row, yet VF writes `SetVINCurrent` — which message/boot exchange carries VIN? IDA pass on the handler + watch unnamed IDs at first boot.
4. Odometer/distance travel: any app-facing surface?
5. Can RPM really be found in an ICCom raw buffer? *(bench experiment via PhysicalMemory mapping — fragile, documentation only)*

## IPC & buses (W2)

6. **RESOLVED (mostly) 2026-12-28 (W2):** ICCom = RTDS **CpuCom** kernel device **`CPM1:`** provided by `cpucom.dll` (SICR/SYSINTR IST; needs **`SH.bin`** SH-core firmware pre-loaded); buffers via `MEM0:`/`MmngrDrv.dll` (IPMMU); ioctls `{1=SEND, 2=RECEIVE, 5=MEMALLOC}`, reply event `EVENT_NAME_<procId>`, payload ≤2020 B — dossiers [cpucom](modules/cpucom.md)/[MmngrDrv](modules/MmngrDrv.md)/[iccom_if](modules/iccom_if.md)/[SharedMem](modules/SharedMem.md)/[shm](modules/shm.md). **Remaining:** ICCom message-ID space (SH-core side); `SH.bin` provenance (not in ROM file section — search other eMMC regions/NOR/protect zone); built-in driver table extractor as a tool (below).
7. **RESOLVED (partial) 2026-12-28 (W2):** L2/L3 mechanisms proven — `NProcSharedMemory` = named `CreateFileMappingW` + 4-byte size header (no ACL); bus = `NEventQueue` + `RegisterProcBit` process bitmask + `NProcMsgForwarder/Receiver` named pipes. **Remaining:** record wire layout, live channel/region names (runtime enumeration — proposed test: hook/enumerate mappings via a native test app).
8. Auto-generate per-domain IPI event tables from `IPILib.dll` exports. *(→ generated page `modules/ipi-event-catalog.md`)*
9. Which processes subscribe to which IPI domains (import graph → static; confirm runtime). *(→ static half: `modules/import-graph.md`)*
9b. `\SD2\APL`: **inventory DONE 2026-12-29** ([APL App Suite](apl-partition.md), `tools/fatinv.py` walk — 34 exes, Qt5 runtime, everything carvable). **Remaining:** carve-all + `importgraph.py` pass; roles for `ADB.exe`/`TOM.exe`/`DiPO.exe`/`customizedMalloc.dll`.
9c. **RESOLVED 2026-12-28 (W3):** `shm.dll` is registered as built-in driver `SHM` (`Dll=shm.dll` in the plaintext cells of `default.hv`) → loaded by **device.exe** at boot, not by an app.
9d. Who wires `NDeviceLib` to its transport (`lpcrt.dll` names `LPC1:`; `NDeviceLib` has neither static import nor literal device string). *Sharpened 2026-12-28:* registry shows a purpose-built **`SUBCPU_SCIF`** driver (`Prefix=SUB`) — inspect `NDeviceLibInitializer`, then snapshot open handles for `SUB<n>:`/`LPC1:`. → [NDeviceLib](modules/NDeviceLib.md)
9e. `NEventWatcher.exe` dossier — 2,274 `NDeviceLib` imports + BT + Melco WLAN + fwpuclnt + USB media: the central platform host beyond its name. *(W4/W5)*

## Registry & drivers (new from W2 — doctrine changed)

6d. **RESOLVED 2026-12-29:** `SH.bin` = the **SH-4 firmware image banks in the eMMC tail** at byte offsets `0x166000000`/`0x167000000` (LE-mode SH-4, base `0x80080000`, `RT_001 · Dec 21 2018 13:51:46`, entry `0x8008010c`; ~560 KiB content each; verified by capstone decode + header LE pointer table; community reports identical offsets on a second car). See [hardware & storage](hardware-storage.md). **2026-12-29 (W3 hunt, interface semantics nailed):** `cpucom.dll` does not *load* SH.bin — `CPM_Init` only checks a handshake register (phys `0xFFEF0040` must read `0xE8080000`, mirroring SH base `0x80080000`); image staging is pre-kernel. No file named `SH.BIN` exists anywhere in the capture (full-eMMC/FAT-8.3/NOR/UTF-16 sweeps: zero). See [cpucom](modules/cpucom.md). **Follow-ons:** (a) image header/container format spec + which pre-kernel stage loads which bank; (b) full SH-4 RE — VCPU→SH **35-byte message table** incl. RPM at bytes 5–6 LE ÷2 (community-measured vs OBD ±2 RPM, 912 samples) — would unlock the message-ID question; (c) **RESOLVED 2026-12-29:** the `FGHD` container at `0x168000000` is the SH-core **sound bank** (chimes/warning sounds; SH code names it "FG") — community supplied the format spec, we verified it byte-exact: 492-byte header (magic, u32 header size, serial — ours `0558191113:` = Nov 2019, YYMM digits — then 58 × (offset,size) pairs from header end, then u32 sum-of-words checksum ✓), payload = **signed 16-bit stereo PCM @ 48 kHz**, ~96 s across 58 clips tiling contiguously (zero gaps/overlaps); six near-silent entries + a 10-entry near-identical variant group, both mirrored on the second car. The W3a "16-bit tables at `0x169000000`" were the PCM itself (retraction). No car data. Full row: [hardware & storage](hardware-storage.md). **Residual:** ~7 MiB non-zero cluster past the container end (`0x16919440C`) untriaged; (d) SH→M-CPU IPI relay catalog (which scalars actually cross over).
6e. **RESOLVED 2026-12-28:** `tools/hive_strings.py` does a full **structural WEC7 hive walk** (key tag `0xC000`, value tag `0xD000` — not the classic CE tags; values chain backwards), 106 driver entries emitted with complete value chains → generated page [driver registry](modules/driver-registry.md). Bonus findings: class drivers live under `Drivers\RSMLD\ClientDrivers\Class`; `SUBCPU_SCIF` (sub-CPU over SCIF) sits in `BuiltIn`; `FDPML` was a string artifact (real key `FDPM`). Machine JSON stays local (`inventory/builtin_drivers.json`).
6f. Closed (superseded by 6e — structural walk achieved). Residual: `boot.hv`/`user.hv` + non-`Drivers` subtrees not yet walked (tool already generalizes).

## Storage / boot (W1 follow-ups)

10. `\SD`/`\SD2`/`\HDD2`/`\HDD3` ↔ MBR partition mapping.
11. Who writes SWDL frames (OTA/UGW hypothesis unproven).
12. Do `NAVI`/`SHCORE`/`APPIMAGE*` NAND regions use the same 0x400000 slot framing?
13. Recovery entry procedure (NOR boot selector mechanics).
14. Dump `UI_WLAN_SECURE` + remaining NOR areas via key walk.
15. GPU identity per generation (SGX vs Rogue across 3.0/3.2).

## Cluster / DIM (opened 2026-12-29, deep-dive W4)

32. DIM zone channel: can a non-Volvo process post `ITEM_UPDATE`/notification items (FDB queues + IPI DIM are ACL-free at transport — does anything authenticate above it?) *(runtime experiment)* → [DIMManager](modules/DIMManager.md)
33. FullAppScreen video transport (how AA content reaches the APIX2 serializer) — capture with `EnableAPIX2Log` → [media & graphics](media-graphics.md#cluster-display-link-apix2-added-2026-12-29)
34. DIM ECU side: gauge-layout customization storage + DIM firmware reachability (the DIM sends diag commands itself — `IPI_DiagReplyDiagCommandFromDIMEvent`; UDS path?) — W7 cross-tie.
35. `DIMManager.exe` deep pass (W4): `WS2` usage, zone wire format from `.csc` templates, keepalive/session state machine.

## App platform (W4)

16. **RESOLVED 2026-12-29 (W4):** QtArbiter package validation = declared version/format checks only (`FormatVersion`, `QtVersionRequirement`, `ApplicationVersion`) — **no code signature anywhere in QtArbiter** (whole-binary sweep; install/update/uninstall phase machine has no validation step) → [dossier](modules/QtArbiter.md#no-signature-check). **Remaining:** who calls `InstallDataValidationLib` (`SwCompatibleCheck*`) — see store-chain page.
16b. FDB client whitelist: **verified from the HMIManager string table — exactly 25 names** ([ipc-buses](ipc-buses.md#hmi-fdb-lane)); the community "~35" estimate is corrected.
17. Store dispatch internals on-unit. *(agent pass in flight — store-chain page)*
18. IVIExtension widget-state handshake beyond existing docs.

## Connectivity (W5)

19. Third-party AP enable path.
20. BT profile access from homebrew apps.
21. `usbecm`/`usbncm` device-mode viability (latch for networking).
22. Workshop WLAN auth chain.
23. USB zero-code tests: hub + 2 sticks count `\UH*` mounts; pad in session *(runtime)*.

## Media (W6)

24. UGM buffer physical addresses/owners from ROM constants.
25. Camera/rear-view path (`CamEvRecv.exe`).

## Diagnostics / security (W7)

26. Homebrew reachability of `IPI_DiagUdsEvent`; ECU scope behind it.
27. Service-history record format.
28. Sensor-record contents.
29. Kernel secure-boot status (needs first-stage material — likely blocked).
30. `\SD2\APL` load-time signature verification: any?

## Meta

31. Version-drift policy: acquire a second firmware version and diff banks? (community ihu-emmc-dump captures from other cars make this feasible.)
