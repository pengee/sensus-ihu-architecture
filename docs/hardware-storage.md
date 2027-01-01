# Hardware & Storage

Evidence base: IHU 3.2 (single unit, SPA), full eMMC + NOR captures of 2026-12-27; hardware profile from SensusProbe field notes and OpenIHU (3.0-era).

## Application processor

- **Renesas R-Car H2**, quad Cortex-A15, ~2 GiB RAM [community: OpenIHU README; field: SensusProbe `platform_notes.md`]
- GPU: **PowerVR family — generation-dependent**. **3.2: Rogue (RGX) proven (W6)** — the only 3D driver is `DDI_RGX.dll` (Renesas IMG DDK `1.2.WINEC7@2829345`, embedded RGX firmware, bank-wide SGX-library hits 0), and `libGLESv2.dll` is a full **OpenGL ES 3.0** driver (own banner + 37 ES3 entry points) — vindicating the field note over the 3.0-era docs [analysis: [media & graphics §GPU identity](media-graphics.md#gpu-identity-closes-oq15)]. 3.0 documentation records SGX / OpenGL ES 2.0 [community: OpenIHU `system-notes.md`] → per-generation mapping stays **open** (OQ15/31).
- A second real-time processor ("SH core", SH-CORE/`SHCORE` regions) handles vehicle-side / radio-side duties — see [IPC & Buses](ipc-buses.md#sh-core) [analysis].

## eMMC (DSK0) — 6,878,658,560 B

MBR layout of the captured unit [analysis: `extract.log`, `manifest.json`]:

| Part | First sector | Size | Notes (contents observed) |
|---|---:|---:|---|
| p1 | 34,816 | ~879 MiB | FAT32. Root: `PartNumber`, `HMIManager`, `Navi`, `Telematics`, `Radio`, `Qt`, `OTAManager`, `FileCleaner`, `AddressBook`, `unlock`, `VFUNC_INFO`, `Backup1/2`, `MapPanel.symb` |
| p2 | 1,835,008 | 640 MiB | FAT32 (root sectors partially torn in the capture — enumeration works via raw 8.3 dir-entry scan + FAT chain read, as in the 2026-12-29 theme carves; the **side-A** app bank - near-identical to p3, not a byte copy: 1,244 of 1,295 common files hash-equal, 51 differ (30 exe / 18 dll / 2 xml / 1 iarc) + 14 p3-only png, PE-dated 2019-02-07 vs 2020-01-27; the DIMTBT `.symb` trio identical) |
| p3 | 3,145,728 | 640 MiB | FAT32. Holds `\APL` application binaries — `QtVictoriaIF.dll`, `IVIExtension.dll` were carved from here [analysis]. Root sectors also partially torn — fall back to raw dir-entry scan when the cluster-2 walk misbehaves [analysis 2026-12-29] |
| p4 | 4,456,448 | ~3.0 GiB | FAT32. Includes `phonetizer`, `Trash`. **Parsing trap (measured 2026-12-29): the BPB claims a 12 GiB volume crammed into the 3.0 GiB allocation** — cluster-chain walks must cap at the partition span or they wander into the OS-tail frame tables (likely origin of "corrupted FAT" experiences). Coverage note for all four parts: every allocated sector is present in the raw dump (non-zero p1 203 MiB / p2 356 MiB / p3 357 MiB / p4 1.87 GiB — the remaining zeros are FAT free space, not truncation) |
| **OS tail** | 10,747,904 | ~1.3 GiB | **Unpartitioned.** Volvo frame-table containers: SWDL, SWDL2, RAMIMAGE, RAMIMAGE2 — see [Boot & OS](boot-os.md) |
| **SH-core banks** | byte offset `0x166000000` / `0x167000000` | 16 MiB slots | **SH-4 firmware ×2 (A/B builds)** — verified 2026-12-29: LE-mode SH-4 image at base `0x80080000` (header LE pointers to `0x80082000`, entry `0x8008010c`, banner `RT_001` + `Dec 21 2018 13:51:46`; clean capstone decode at `0x80083370` incl. delay-slot branches); ~560 KiB real content each. This is the blob `cpucom.dll` requires as **`SH.bin`** [analysis; corroborated independently by community — same offsets on another car]. Runs ANC noise-cancelling + warning sounds, matching shm.dll's SH4A/audio-register monitoring (W2) |
| **FGHD sound bank** | `0x168000000`+ | 492 B header + 18,432,544 B payload | **SH-core sound bank** — chimes/warning sounds; the SH-4 code calls this part "FG" [community]. Format (community spec, **byte-verified on our dump**): `FGHD` magic, u32 header size = 492, serial field (2-byte prefix + ASCII `0558191113:` — digits carry YYMM: ours Nov 2019, second car Jan 2021), then **58 × (u32 offset, u32 size)** pairs counted from the end of the header — our table tiles the payload **contiguously, zero gaps, zero overlaps** — last 4 bytes = **sum of all u32 words before it** (verified exact). Payload: **raw signed 16-bit stereo PCM @ 48 kHz**, ~96 s in 58 clips (0.03–9.5 s); six near-silent entries and one 10-entry group of near-identical 1.5 s variants (mean abs delta ≈ 2/32768) — both behaviors independently mirrored on the second car. **No car data** [community + our payload statistics]. The "16-bit table at `0x169000000`" from the W3a survey *is* this PCM — retraction. The container is **footer-terminated and varies per unit**: our `FGFT` sits at `0x16919440C`, a community **IHU 3.0** unit's (serial `1060812901`) at `0x169190A900` — its bank ~231 KiB smaller. On that 3.0 sample our YYMM digit-reading of the serial does not reproduce, so the serial field layout likely differs across generations [community 2026-12-29] |
| **ANC variant table** | `0x16C000000` | 48 × 128 KiB = 6 MiB | Per-variant tables for the SH-core **active noise cancellation** — **byte-verified on ours and reported structurally identical on a community IHU 3.0 dump** 2026-12-29: the tail province **persists across generations**. Every slot starts `"Vi"` + one **odd byte** (`0x01…0x5F` → 1, 3, … 95). Variant name at `+0x62`: ours `316A3T8TSL`, `316D1T6TSR`, `316M4T5PYX`…; the community car's are `431D3T8TSL` style — reading [inference, both-unit data]: a 3-digit head token that **differs per unit** (ours `316`, the community 3.0 car's `431` — meaning unknown, not a simple platform split), group letter (A/D/M), variant digit, **engine code T5/T6/T8** (all seen), then a trim letter and a trailing **L/R drive-side letter** (holds except our four `M`-group slots ending `PYX`/`3YX`). Part-number field at `+0x4A`: populated **only in slot 0 in both dumps** — ours `32247729`, the community car's `32343610` matches a part its IHU reports over OBD → production-stamped field, and a nice cross-anchor [community + verified bytes]. Spare slots are marked literally `Unused` (ours: 10 + one blank; the community car: 12). Almost certainly the `ANCPARAM` region in `Diag.exe NANDMemoryMap` (below) — the only ANC entry on the updatable-region list [analysis] |

Device end: `0x19A000000` (6560 MiB). Beyond the SH banks the tail is mostly zero except the FGHD sound bank and the ANC variant table — a province outside the MBR **and** outside the four CE banks; the W0 region inventory stops at RAMIMAGE2 (~`0x164000000`), so these offsets were previously unmapped. A `FGHD` magic scan of the whole tail (`0x158000000` → device end) finds exactly **one** instance — no second sound bank. The previously-untriaged "~7 MiB cluster" past the container end **RESOLVED 2026-12-29**: it *is* the ANC variant table above — and the run from container end to `0x16C000000` is **all zeros on both cars** (ours re-scanned, community car reported).

### Install sides and the `PartNumber` folder (2027-01-01, credit daifuku-labs)

Each install side pairs an app bank with an OS bank - **side A = p2 + RAMIMAGE, side B = p3 + RAMIMAGE2** - and p1's root `PartNumber` folder is the authoritative map: `PartNumber1.bin` describes side A, `PartNumber2.bin` side B (slot labels, not ages - a community V90 carries its *newer* build on side A). Format: `NBP_PARTNUM_V100`, one 128-byte record per package - Volvo part number (ASCII), 2-letter revision, version bytes, `SPA_APPLICATION` label - plus a per-unit serial field **not reproduced here**. A third bin (`PartNumber3.bin`) exists on this unit holding later-band part numbers (`3244xxxx`/`3247xxxx`) whose role is unmapped (open question). Side fingerprints measured here: A PE-dated 2019-02-07 (OS string `00.88.08` in `NSystemInfoLib.dll`), B PE-dated 2020-01-27 (string `08.13.05`, release week 20w21) → [IHU Generations §three-build timeline](ihu-generations.md#the-three-build-name-plane-timeline-2027-01-01) [analysis + community: issue #3].

The `p1 = \SD, \SD2 = ?` mount mapping is **open** (AppLoader mounts `\SD`/`\SD2` [community: OpenIHU `system-notes.md`]).

### Vendor read-protect zone [proven — field]

A read-protect area sits just after the MBR: reads there return zero-filled sectors (first bad LBA 0x7, error 0x9; 16,386 zeroed sectors on a full-device read; zone start satisfies `LBA % 512 == 7`). Never treat an all-bad window as a dead device. Evidence: SensusProbe QZ field run + `handoff_32_constants.md` §7 [field]; identical behavior reported by [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump) [community].

## NOR (12 MiB, `nor-full.bin` = 12,582,912 B)

- Live/journaling — dump twice to confirm freshness [field: SensusProbe].
- **`BKUP03` backup table + `SPA+_BKUPTBL` key table fully decoded** (66 areas/keys): see SensusProbe [`analysis_nor_bkuptbl_20261226.md`](https://github.com/pengee/SensusProbe/blob/master/docs/analysis_nor_bkuptbl_20261226.md) [analysis].
- At-rest envelope contains cleartext-adjacent PII (phone numbers etc.) in some areas — audit in SensusProbe `analysis_backup_keys_format_20261226.md`; blobs stay stick-private [field].
- `UI_COM_SECURE_*` areas are 4 KiB empty stubs on this unit [analysis]; `UI_WLAN_SECURE` (area 33, offset 0x4C0800) is mapped in the key table but **never dumped** → [open question](open-questions.md) — and now positively referenced by `WLAN.exe` (UTF-16; workshop-WLAN credential home, [Connectivity §wlan](connectivity.md#wlan)) [analysis W5].

## NAND memory map (Diag.exe view)

35 regions enumerated by `Diag.exe NANDMemoryMap`, incl. `NAVI`, `SHCORE`/`SHCORE2`, `SNAPSHOT*`, `SPEECH_DB`, `APPIMAGE1/2`, `FRSOUND`, `ANCPARAM` [analysis: SensusProbe `platform_notes.md`; ihu-emmc-dump README] — whether these use the same 4 MiB slot framing as RAMIMAGE/SWDL is **open**.

## Secondary storage

- **DSK2: ~100 GB HDD** (media/maps) [field: SensusProbe QJ]. ATA unlock derives from a hardcoded string in the firmware — publicly documented by [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump); linked, not republished here [community].
- USB sticks mount as `\UH*`; port power budget ≈ 500 mA total [analysis: platform notes].

## Open questions

1. `\SD`/`\SD2`/`\HDD2`/`\HDD3` ↔ MBR partition mapping. Runtime-volume evidence 2026-12-30 ([MapUpdate](modules/MapUpdate.md#storage-mapping-evidence-feeds-hardware-storage-oq)): HDD2 = map data, HDD5 = content/cache (SDS/TTS/MusicSQ/ADB + staging), HDD3 = Qt apps — the mount *namespace* is decoded (NDEV table in [MapUpdate](modules/MapUpdate.md#the-mount-namespace-ndev-what-can-be-mounted-at-all-2026-12-30): `\HDD`…`\HDD9`, `\UH`…`\UH9`, `\SD`, `\CD-ROM`, `\ramdisk[2]`, `\Remote\*` — what remains is which physical region backs each letter at runtime.
2. GPU identity per generation (SGX vs Rogue across 3.0/3.2). **3.2 half RESOLVED 2026-12-29 (W6)** — Rogue/RGX + user-mode GLES 3.0 (see §Application processor); 3.0/3.1 still open → OQ15/OQ31.
3. `UI_WLAN_SECURE` and remaining NOR areas: dump via backup-key walk.
4. NAND region framing (see above).
