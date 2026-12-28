# Hardware & Storage

Evidence base: IHU 3.2 (single unit, SPA), full eMMC + NOR captures of 2026-12-27; hardware profile from SensusProbe field notes and OpenIHU (3.0-era).

## Application processor

- **Renesas R-Car H2**, quad Cortex-A15, ~2 GiB RAM [community: OpenIHU README; field: SensusProbe `platform_notes.md`]
- GPU: **PowerVR family — generation-dependent**: 3.0 documentation records SGX / OpenGL ES 2.0 [community: OpenIHU `system-notes.md`], while the 3.2 unit's field notes report a Rogue-class GPU with GLES 3.0 [field: SensusProbe `platform_notes.md`] → **open**: exact mapping per generation.
- A second real-time processor ("SH core", SH-CORE/`SHCORE` regions) handles vehicle-side / radio-side duties — see [IPC & Buses](ipc-buses.md#the-m-cpu-and-the-sh-core) [analysis].

## eMMC (DSK0) — 6,878,658,560 B

MBR layout of the captured unit [analysis: `extract.log`, `manifest.json`]:

| Part | First sector | Size | Notes (contents observed) |
|---|---:|---:|---|
| p1 | 34,816 | ~879 MiB | FAT32. Root: `PartNumber`, `HMIManager`, `Navi`, `Telematics`, `Radio`, `Qt`, `OTAManager`, `FileCleaner`, `AddressBook`, `unlock`, `VFUNC_INFO`, `Backup1/2`, `MapPanel.symb` |
| p2 | 1,835,008 | 640 MiB | FAT32 (root listing partially corrupted by LFN debris) |
| p3 | 3,145,728 | 640 MiB | FAT32. Holds `\APL` application binaries — `QtVictoriaIF.dll`, `IVIExtension.dll` were carved from here [analysis] |
| p4 | 4,456,448 | ~3.0 GiB | FAT32. Includes `phonetizer`, `Trash` |
| **OS tail** | 10,747,904 | ~1.3 GiB | **Unpartitioned.** Volvo frame-table containers: SWDL, SWDL2, RAMIMAGE, RAMIMAGE2 — see [Boot & OS](boot-os.md) |

The `p1 = \SD, \SD2 = ?` mount mapping is **open** (AppLoader mounts `\SD`/`\SD2` [community: OpenIHU `system-notes.md`]).

### Vendor read-protect zone [proven — field]

A read-protect area sits just after the MBR: reads there return zero-filled sectors (first bad LBA 0x7, error 0x9; 16,386 zeroed sectors on a full-device read; zone start satisfies `LBA % 512 == 7`). Never treat an all-bad window as a dead device. Evidence: SensusProbe QZ field run + `handoff_32_constants.md` §7 [field]; identical behavior reported by [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump) [community].

## NOR (12 MiB, `nor-full.bin` = 12,582,912 B)

- Live/journaling — dump twice to confirm freshness [field: SensusProbe].
- **`BKUP03` backup table + `SPA+_BKUPTBL` key table fully decoded** (66 areas/keys): see SensusProbe [`analysis_nor_bkuptbl_20261226.md`](https://github.com/pengee/SensusProbe/blob/master/docs/analysis_nor_bkuptbl_20261226.md) [analysis].
- At-rest envelope contains cleartext-adjacent PII (phone numbers etc.) in some areas — audit in SensusProbe `analysis_backup_keys_format_20261226.md`; blobs stay stick-private [field].
- `UI_COM_SECURE_*` areas are 4 KiB empty stubs on this unit [analysis]; `UI_WLAN_SECURE` (area 33, offset 0x4C0800) is mapped in the key table but **never dumped** → [open question](open-questions.md).

## NAND memory map (Diag.exe view)

35 regions enumerated by `Diag.exe NANDMemoryMap`, incl. `NAVI`, `SHCORE`/`SHCORE2`, `SNAPSHOT*`, `SPEECH_DB`, `APPIMAGE1/2`, `FRSOUND`, `ANCPARAM` [analysis: SensusProbe `platform_notes.md`; ihu-emmc-dump README] — whether these use the same 4 MiB slot framing as RAMIMAGE/SWDL is **open**.

## Secondary storage

- **DSK2: ~100 GB HDD** (media/maps) [field: SensusProbe QJ]. ATA unlock derives from a hardcoded string in the firmware — publicly documented by [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump); linked, not republished here [community].
- USB sticks mount as `\UH*`; port power budget ≈ 500 mA total [analysis: platform notes].

## Open questions

1. `\SD`/`\SD2`/`\HDD2`/`\HDD3` ↔ MBR partition mapping.
2. GPU identity per generation (SGX vs Rogue across 3.0/3.2).
3. `UI_WLAN_SECURE` and remaining NOR areas: dump via backup-key walk.
4. NAND region framing (see above).
