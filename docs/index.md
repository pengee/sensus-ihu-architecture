# Volvo Sensus IHU Architecture

A community reference for the **Volvo Sensus Infotainment Head Unit (IHU)** found in the SPA platform — Windows CE 7 on a Renesas R-Car application processor — built from static analysis of CRC-verified firmware captures and community field results. It answers three questions: **how the systems interact**, **where data flows**, and **what is available to applications**.

!!! warning "Read first"
    This wiki **describes** firmware; it never ships it. No Volvo binaries, dumps, or disassembly are committed here — see [Legal & Ethics](legal.md). Analysis findings are community research on your own hardware: **not affiliated with, or endorsed by, Volvo Cars**. Work on a vehicle is at your own risk; only experiment on a **parked** car.

## Evidence base

| Item | Value |
|---|---|
| Primary dump | IHU 3.2 full eMMC (DSK0, 6,878,658,560 B) + NOR (12 MiB), captured 2026-12-27, CRC-verified twice ([SensusProbe QZ session](https://github.com/pengee/SensusProbe), and community [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump)) |
| Extracted OS banks | RAMIMAGE/RAMIMAGE2 (main CE7, 407 modules + 150 files each), SWDL/SWDL2 (recovery, 307 + 136) |
| OS build | Windows CE 7 build 2824 (3.2) [field: SensusProbe `platform_notes.md`] |
| Hardware | Renesas R-Car H2, quad Cortex-A15, ~2 GiB RAM (3.2) [community: OpenIHU; field: SensusProbe] |

Claims on pages carry tags — `[field:]` measured on hardware, `[analysis:]` from dump study, `[community:]` from public community sources — and a status: **proven**, **inferred**, or **open**. See [Contributing](contributing.md) for the full convention.

## Where things stand

| Page | Subsystem | Status |
|---|---|---|
| [Hardware & Storage](hardware-storage.md) | SoC, eMMC/NOR maps, protect zone | consolidated (W1) |
| [IHU Generations](ihu-generations.md) | 3.0/3.1/3.2 developer deltas, runtime detection | new — community ask (W8) |
| [Boot & OS](boot-os.md) | boot chain, ROM banks, SWDL frames, hives | consolidated (W1) |
| [IPC & Buses](ipc-buses.md) | NProcSharedMemory, IPILib, ICCom/CPUCOM (`CPM1:`), shm, FDB | **W2 done** (interface level; runtime follow-ups tracked) |
| [Vehicle Data Plane](vehicle-data.md) | VehicleFunction, APS shared memory, QIVI, PhysicalMemory | solid seed (W3 pending) |
| [App Platform & HMI](app-platform.md) | Qt tiles, HMIManager, install channels | cross-linked stub — W4 |
| [Connectivity](connectivity.md) | WLAN→TEM façade, telematics command bus, car-IP, firewall verdict, BT, discovery, USB-net | report — W5 |
| [USB Stack](usb-stack.md) | controllers, `URS1:` role switch, class drivers, `\UH*` mounts, HID/gamepad verdict | analyzed (W6) |
| [Media & Graphics](media-graphics.md) | Rogue GPU, DTD composition, UGM, HW decode, wave audio, rear-view path | analyzed (W6) |
| [Diagnostics & Updates](diagnostics-updates.md) | Diag.exe virtual ECU, UDS lane, fan-out bus, workshop data plane, update chain | analyzed (W7) |
| [Security](security.md) | MIKE hives, signature gates, physical memory, diag plane | seeded — W7 |
| [Module Index](modules/index.md) | all 407 ROM modules, triaged | generated; reports pending |
| [Open Questions](open-questions.md) | the tracked research backlog | live |

## Contribute data from your unit

The cross-generation map is thin: 3.2 is fully dumped (this wiki's basis), 3.1 has **one** community read, 3.0 has none. The cheapest high-value contribution is a **read-only census** from your unit - [SensusProbe](https://github.com/pengee/SensusProbe) with the eMMC capture unchecked - sharing the hardware / GPU / module lines from its report. No registry values, no crash logs, no files are needed and none should be posted; the wiki describes data, it never collects it. Priorities, step-by-step submission rules, and what happens to your data: [Contributing - Submitting hardware data](contributing.md#submitting-hardware-data-census).

## Reading order

For a first pass: [Boot & OS](boot-os.md) → [IPC & Buses](ipc-buses.md) → [Vehicle Data Plane](vehicle-data.md). For app developers: [App Platform & HMI](app-platform.md) and the [Sources & Credits](sources.md) SDK map. For how this knowledge is produced: [Methodology & Tooling](methodology.md).
