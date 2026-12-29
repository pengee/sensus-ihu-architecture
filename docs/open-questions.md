# Open Questions

The tracked research backlog. Rules: one line = one question; link the page it belongs to; add the cheapest decisive test; mark **runtime** for anything needing the car or the bench. Resolve by PR: answer on the subsystem page, strike here with date.

## Vehicle data (W3)

1. **Live fuel level location** — open `APS_SharedMemMemory*` regions, hexdump, correlate vs gauge while refueling. *(runtime — one trip)* → [Vehicle Data Plane](vehicle-data.md)
2. APS region binary layouts (struct recovery for tire pressure / consumption / profiles).
3. VF→IPI numeric signal ID catalog; iccom message encoding (shared with W2).
4. Odometer/distance travel: any app-facing surface?
5. Can RPM really be found in an ICCom raw buffer? *(bench experiment via PhysicalMemory mapping — fragile, documentation only)*

## IPC & buses (W2)

6. **RESOLVED (mostly) 2026-12-28 (W2):** ICCom = RTDS **CpuCom** kernel device **`CPM1:`** provided by `cpucom.dll` (SICR/SYSINTR IST; needs **`SH.bin`** SH-core firmware pre-loaded); buffers via `MEM0:`/`MmngrDrv.dll` (IPMMU); ioctls `{1=SEND, 2=RECEIVE, 5=MEMALLOC}`, reply event `EVENT_NAME_<procId>`, payload ≤2020 B — dossiers [cpucom](modules/cpucom.md)/[MmngrDrv](modules/MmngrDrv.md)/[iccom_if](modules/iccom_if.md)/[SharedMem](modules/SharedMem.md)/[shm](modules/shm.md). **Remaining:** ICCom message-ID space (SH-core side); `SH.bin` provenance (not in ROM file section — search other eMMC regions/NOR/protect zone); built-in driver table extractor as a tool (below).
7. **RESOLVED (partial) 2026-12-28 (W2):** L2/L3 mechanisms proven — `NProcSharedMemory` = named `CreateFileMappingW` + 4-byte size header (no ACL); bus = `NEventQueue` + `RegisterProcBit` process bitmask + `NProcMsgForwarder/Receiver` named pipes. **Remaining:** record wire layout, live channel/region names (runtime enumeration — proposed test: hook/enumerate mappings via a native test app).
8. Auto-generate per-domain IPI event tables from `IPILib.dll` exports. *(→ generated page `modules/ipi-event-catalog.md`)*
9. Which processes subscribe to which IPI domains (import graph → static; confirm runtime). *(→ static half: `modules/import-graph.md`)*
9b. Enumerate the full `\SD2\APL` app-set import graph (carve all APL modules, extend `importgraph.py` input) — current static picture covers ROM + 2 carves only.
9c. Who `LoadLibrary`s `shm.dll` (zero static importers) — runtime module-list trace.

## Registry & drivers (new from W2 — doctrine changed)

6d. **RESOLVED 2026-12-29:** `SH.bin` = the **SH-4 firmware image banks in the eMMC tail** at byte offsets `0x166000000`/`0x167000000` (LE-mode SH-4, base `0x80080000`, `RT_001 · Dec 21 2018 13:51:46`, entry `0x8008010c`; ~560 KiB content each; verified by capstone decode + header LE pointer table; community reports identical offsets on a second car). See [hardware & storage](hardware-storage.md). **Follow-ons:** (a) image header/container format spec + which stage loads which bank; (b) full SH-4 RE — VCPU→SH **35-byte message table** incl. RPM at bytes 5–6 LE ÷2 (community-measured vs OBD ±2 RPM, 912 samples) — would unlock the message-ID question; (c) inventory the **`FGHD` container at `0x168000000`** (~18 MiB + 7 MiB cluster, embedded `0558191113:` serial) and the 16-bit tables at `0x169000000`; (d) SH→M-CPU IPI relay catalog (which scalars actually cross over).
6e. Ship `tools/hive_strings.py`: neighborhood extractor for `Drivers\BuiltIn` (`Prefix/Dll/Index/DisplayName/Key`) over plaintext cells of `default.hv`; publish the driver table (device name ↔ DLL ↔ order) as a generated page.
6f. Full MIKE cell parser (only if extractor proves insufficient).

## Storage / boot (W1 follow-ups)

10. `\SD`/`\SD2`/`\HDD2`/`\HDD3` ↔ MBR partition mapping.
11. Who writes SWDL frames (OTA/UGW hypothesis unproven).
12. Do `NAVI`/`SHCORE`/`APPIMAGE*` NAND regions use the same 0x400000 slot framing?
13. Recovery entry procedure (NOR boot selector mechanics).
14. Dump `UI_WLAN_SECURE` + remaining NOR areas via key walk.
15. GPU identity per generation (SGX vs Rogue across 3.0/3.2).

## App platform (W4)

16. QtArbiter package validation rules (signature? path checks?).
17. Store dispatch internals on-unit.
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
