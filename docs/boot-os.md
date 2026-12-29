# Boot & OS

Evidence base: IHU 3.2 dump (banks A/B) + OpenIHU boot-chain notes.

## Boot chain

```mermaid
flowchart TD
    A[AppLoader.exe] -->|mounts \\SD, \\SD2| B[Startup.exe 'SYMBIO']
    B -->|group table, event-gated| C[g1 HMIManager]
    B --> D[g2 VehicleFunction]
    B --> E[g3 TOM/AMM · g4 Navi/BT/RSM · g5 Player/Radio · …]
    B --> F[g11 QtArbiter — runs Qt tile apps]
    B --> G[g19 WatchDog]
```
[community: OpenIHU `system-notes.md`]

HMIManager, VehicleFunction and Navi are in the OS image itself; the rest of the app set lives on the eMMC app partitions (`\SD2\APL\*.exe`) [community].

W6 addendum — `AppLoader.exe` also contains a **debug-mode USB app loader**: `[AppLoader] LoadApplicationFromUSB err` runs only after `debug mode Check OK` + `S502 check[OK]` (1× each — debug-state read via `PHYSICAL_MEMORY`), enumerates mass storage via `Drivers\USB\ClientDrivers\Mass_Storage_Class` + `IsUsbMassStorageClass` (2×), verifies files (`Verify OK`/`FileVerify`), then `MountPartition` (4×) and launches — a *debug-state* boot path, distinct from the production VBF chain ([USB stack §storage](usb-stack.md#storage-mounts-uh-naming-no-autoplay); [store chain](store-install-chain.md)) [analysis: AppLoader.exe strings].

## OS images in the eMMC tail (A/B banks)

The unpartitioned tail holds Volvo frame-table containers (4 MiB slots, LZ4): **SWDL / SWDL2** (recovery kernels, NAND items 0x09 / 0x0c) and **RAMIMAGE / RAMIMAGE2** (main WEC7 OS, OTA banks 0x39/0x3f), with the active bank selected via the NOR boot selector [analysis: `manifest.json`, `extract.log`; community: ihu-emmc-dump README].

| Bank | Modules | Files | Role |
|---|---:|---:|---|
| RAMIMAGE / RAMIMAGE2 | 407 | 150 | main CE7 OS (OTA A/B) — identical name sets [analysis: bank diff] |
| SWDL / SWDL2 | 307 | 136 | recovery kernel (identical name sets) |
| Δ | 103 modules exist only in RAMIMAGE | | media/connectivity pieces absent from recovery |

Extraction: `extract-regions.py` (community toolchain, see [Methodology](methodology.md)) — 0 failures across all banks on the primary image.

### SWDL frame protocol — [community/analysis: SensusProbe `analysis_swdl_frames_20261226.md`] {#swdl-frames}

Slot size `0x400000`; per-frame 12-byte header `{sum32, decoded size, frame size}`; payload raw LZ4 with checksum. **RESOLVED 2026-12-29 (W4):** the on-device SWDL frame writer is `Diag.exe` (`WriteBin_SDMemory` on `DSK0:`/`DSK2:`), dispatched by `OTAManager.exe` and fed over IPI by every channel incl. the `UGW.exe` K2L/UDS gateway → [store & install chain](store-install-chain.md).

## Registry hives — "encrypted" needs an asterisk {#registry-hives}

`boot.hv`, `default.hv`, `user.hv` carry the **`MIKE`** magic at offset 8 — but **2026-12-28 re-examination proved the cell bodies are plaintext**: `Drivers\BuiltIn` entries (`CPUCOM` → `cpucom.dll`, `SHM` → `shm.dll` + its `RecArea*` values, `MMNGR` → `MmngrDrv.dll`, `FDPM` → `FdpmDrv.dll`, …) are readable as plain UTF-16 strings inside `default.hv` [analysis: byte-verified]. **Update 2026-12-28: a proper parser now exists** — `tools/hive_strings.py` does a full **structural WEC7 cell walk** (key cells tag `0xC000`, value cells `0xD000` — *not* the `0x6b`/`0x76` tags of older CE; values chain backwards via `prevId`) and emits the generated **[driver registry](modules/driver-registry.md)**: 106 driver entries from the `Drivers` subtree, all value chains complete. Notable structural fact: storage/USB/sub-CPU class drivers (`CPUCOM`, `SHM`, EHCI/OHCI, MMC, `SUBCPU_SCIF`, iPod, BT…) hang under `Drivers\RSMLD\ClientDrivers\Class`, while `BuiltIn` mostly holds the network stack + services. The old doctrine ("dead end without the OEM key") is retired even for formal parsing. [analysis]

*Retraction 2026-12-28:* the earlier `FDPML` key name was a raw-string artifact (`FDPM` + the following cell's size byte) — the key is `FDPM`.

## OS profile & quirks (3.2)

- Windows CE 7 **build 2824**; debug Qt DLLs present in `\HDD3\Qt\Essential` [field: SensusProbe `platform_notes.md`]
- coredll has no `SetEvent`/`ResetEvent` exports — use `EventModify(h, 3)` / `EventModify(h, 2)` [community: OpenIHU `system-notes.md`]
- Watchdog resets the unit on certain audio-video paths (observed in field) [field: SensusProbe]
- Display: 768×1024 portrait center stack; Qt apps get EGL/GLES surfaces [community: OpenIHU]

## Open questions

1. **RESOLVED 2026-12-29 (W4):** SWDL frame writer = `Diag.exe` (arbiter `OTAManager.exe`; UDS relay `UGW.exe`) → [store & install chain](store-install-chain.md).
2. Recovery flow: how SWDL banks are entered from the boot selector.
3. Any MIKE key derivation attempts beyond "magic at offset 8" — none recorded; treat as closed unless new material appears.
