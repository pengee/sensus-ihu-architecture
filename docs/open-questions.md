# Open Questions

The tracked research backlog. Rules: one line = one question; link the page it belongs to; add the cheapest decisive test; mark **runtime** for anything needing the car or the bench. Resolve by PR: answer on the subsystem page, strike here with date.

## Vehicle data (W3)

1. **Live fuel level location** — open `APS_SharedMemMemory*` regions, hexdump, correlate vs gauge while refueling. *(runtime — one trip)* → [Vehicle Data Plane](vehicle-data.md)
2. APS region binary layouts (struct recovery for tire pressure / consumption / profiles).
3. VF→IPI numeric signal ID catalog; iccom message encoding (shared with W2).
4. Odometer/distance travel: any app-facing surface?
5. Can RPM really be found in an ICCom raw buffer? *(bench experiment via PhysicalMemory mapping — fragile, documentation only)*

## IPC & buses (W2)

6. ICCom backing driver, mailbox physical addresses, ID space.
7. NEvent wire format over `NProcSharedMemory` (headers, ring layout, region naming convention).
8. Auto-generate per-domain IPI event tables from `IPILib.dll` exports.
9. Which processes subscribe to which IPI domains (import graph → static; confirm runtime).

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
