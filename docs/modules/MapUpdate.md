# Module report: `MapUpdate.exe`

**Status:** analyzed (write-lane pass 2026-12-30)
**Buckets:** app-service — **Present in:** APL ☑ (`\SD2\APL\MapUpdate.exe`, sha256-12 `3094b1b94888`, 30 strings + `C:\SPAIHU\M-CPU\MapUpdate\src\…` source paths)
**Evidence base:** IHU 3.2, APL carve `fatout/apl/MapUpdate.exe` (strings + imports) [analysis: 2026-12-30].

## Role

The OEM **large-content installer for navigation maps**: takes a media package (SD/USB) or an OTA-staged folder and installs map data into the map volume, with full ("UR") and differential flows, resume, and a checksum manifest. One of the 25 whitelisted HMIManager FDB clients; every sibling handshake goes over the ACL-free IPI bus ([ipc-buses](../ipc-buses.md)).

The process was previously known only from its [APL import row](apl-imports.md); this pass reads its write path end to end.

## Imports [analysis]

`IPILib` (147 — ANDROIDAUTO-sibling domains: `OTA`, `DataServer`, `Diag`, `HMIManager`, `MapUpdate` ExtIF), `NStandardLib` (92), `UICommonLib` (81 — FDB service base), **`NStorageLib` (49 — `NFileManager::Mount/UnMount/MountDirectory/GetPartitionInfo(NDEV)`)**, `NEventBaseLib` (19), `NDeviceLib` (11 — `NHDDSystem` events), `COREDLL` (119), `AppSettingLib` (16), `EBLib` (5), `bsPatchLib` (5).

## Write pipeline (strings, proven direction)

```
media (SD/USB: mediaType+mediaPath)          OTA-staged folder (m_FolderPath)
        │ NotifyMediaInserted                     NotifyInstallEvent
        ▼                                              │
 CheckInsertedMedia ── reads ManageFile / SettingFile / DBINFO,
 │                     sha256sums.txt manifest, CHECKSUM entries,
 │                     HDD_PART.TXT (partition layout), VBF check (*.vbf)
 ▼
 permission handshake (IPI, application-level ONLY):
 │   IPI_DataServer::RequestInstallPermissionMapUpdate   (DTS)
 │   IPI_OTAManager::RequestInstallPermission [aplname]  (OTA installs)
 ▼
 staging: \HDD5\MapUpdate                       threads: MUMediaReadThread → MUHDDWriteThread
 ▼
 target: map volume HDD2 — ROOT.NDS / PRODUCT.NDS / DBINFO (NDS map DB),
 │   UR (full): URUpdateStart checks HDDFreeSize vs mapDataTotalSize → copy → REPLACE
 │   DIFF:      DiffUpdateStart → patch → DiffReplace
 │   resume:    COPY_RESUME_CHK_FILE; completion marker CopyCompleteMDM.txt
 ▼
 verify: resCheckCRC + resVerCheck + sha256 manifest — integrity + version
     compatibility. NO signature check anywhere (consistent with W4b verdict).
```

- **HDD watch:** `OnHDDStatEvent [HDD2 Mount:%d][HDD5 Mount:%d][ReadAccess:%d][WriteAccess:%d][ErrorStatus]` — the app treats the \HDD volumes as ordinary mounts with explicit read/write access flags ([NStorageLib](../reference/index.md)).
- **Compatibility gates are advisory:** the UR request carries `NoCheckUrVersion` / `NoCheckUrCompatible` flags — the OEM flow itself can skip version/compat checks (send path in `MUUserInterface::URUpdateReqURUpdateStart`).
- **FIM domain:** `OnIPI_MapUpdateFIMActivateMapEvent [Market:%s]`, `FIMCopyProtection [Area:%s]`, `FIMAllMapVersionRequest`, `BackUpInit` — market/region activation + copy protection handled by [FIM](apl-imports.md), state mirrored in APS (`APSMapPath/APSMapAvailable/APSMapUpdateFlag`).
- **Diag surface:** `DiagCmdNavigationMapDataInformationEFB1…EFBA` (UDS read handlers for map DB state) + `ReplyDiagCommandFromMapUpdate` — the tool-visible face of the same state.
- **Erase:** `DiagCmd (AllMapsErase) … trash move error` — erase = move-to-trash, like QtArbiter's package delete.

## Storage-mapping evidence (feeds hardware-storage OQ)

Runtime volume letters the strings pin down: **HDD2 = map-data volume** (`HDD2\MAP_DATA\…` VRDB paths in HMIManager confirm; NDS DBs land here), **HDD5 = content/cache volume** (`\HDD5\SDS\Cache\…`, `\HDD5\TTS`, `\HDD5\MusicSQ\`, `\HDD5\AddressBook\` per HMIManager; MapUpdate stages here), **HDD3 = app/Qt volume** (`d/HDD3/Qt` in HMIManager; the QtArbiter home `\HDD3\Qt\0x…` in [store chain](../store-install-chain.md)). The exact \HDDx ↔ eMMC-partition / DSK2-HDD mapping stays open (hardware-storage OQ 1).

### The mount namespace (`NDEV`) — what can be mounted at all (2026-12-30)

`NStorageLib.dll` decompiled (`NFileManager::MakeDirPath` switch + `NFileHandlerProxy::Mount(NDEV
→ RPC to [NEventWatcher](NEventWatcher.md)`, which performs the actual `MountDirectory`) yields the full
fixed volume namespace [analysis]:

| NDEV | Root | | NDEV | Root |
|---:|---|---|---:|---|
| 10 | `\HDD` | | 28–36 | `\UH` … `\UH9` |
| 11 | `\HDD2` | | 3 | `\SD` |
| **12** | **`\HDD3`** (Qt apps — themes) | | 6 | `\CD-ROM` |
| 13–18 | `\HDD4` … `\HDD9` | | 8, 9 | `\ramdisk`, `\ramdisk2` |
| 5, 7, 19–27 | `\Remote\T/S/J…R` | | 2, 4, 37–45 | `NoMount`/`NoMount2…9` (placeholders) |

The names are StorageManager roots (`NoMountN` entries are registry-profile placeholders), i.e. every
volume — **including the app bank at `\HDD3`** — is addressable through the one generic `Mount(NDEV)`
RPC. Whether a given mount comes up read-write at runtime is a per-volume StorageManager policy question
(the `NHDDStatEvent` ReadAccess/WriteAccess flags report it) — the car-trip test for the theme pack is
now exactly: `Mount(12)`, check WriteAccess, drop a modified `.symb`, reboot, look at the cluster.


## Verdict for the theme-pack question (OQ 47)

`MapUpdate` is **not a theme transport** — its content target is the map volume, not the app-bank FATs where the `.symb` themes live ([DIMManager §symb format](DIMManager.md#symb-archive-format-fully-decoded)). But it settles three things that matter for a homebrew write lane [analysis]:

1. **The \HDD volumes are ordinary FAT mounts** that userland apps mount/unmount and write through `NStorageLib::NFileManager` — there is no privileged writer; the access question is a mount-flag question, not a driver question.
2. **The OEM itself ships a complete content-installer pattern** (media → staging → manifest-verify → replace, with resume + free-space check) whose only gates are **application-level IPI permission handshakes** on an ACL-free bus — a homebrew pack installer is architecturally unremarkable.
3. **Nothing signs content.** Checksums + version/compat only — and the compat check is skippable by design.

Remaining for a theme pack: prove at runtime that the app-bank volume accepts writes (is its mount RW on the live unit?) and that DIM re-reads `.symb` after a change *(car trip — one stick + one reboot test)*.

## Open questions

1. `HDD_PART.TXT` + ManageFile/SettingFile/DBINFO file formats (the media package contract) — worth a parse pass if a community map-tool ever materializes.
2. Does the map volume physically live on the DSK2 100 GB HDD or an eMMC partition? (HDD2 mount source — runtime `GetPartitionInfo` dump settles it.)
3. `NoCheckUr*` flags: which sender sets them (dealer tooling), and what validates the package in that mode.
4. OTA flow detail: `m_FolderPath` origin (WSCF download dir?) — OTA map delivery lands where before MapUpdate runs.

## Evidence log (dated, append-only)

- 2026-12-30 — write-lane pass on the APL carve: pipeline, staging/verify, permission gates, FIM/Diag surfaces, storage-letter evidence above. Strings + imports only (script `ihu-dump-analysis/phaseA/mapupdate_pass1.py` + targeted extracts); no dumps committed. Cross-links: [apl-imports row](apl-imports.md), [store & install chain](../store-install-chain.md) (QtArbiter deploys packages to `\HDD7`/`\HDD3` — a *separate* writer from this one).

- 2026-12-30 — NDEV namespace decoded: `NStorageLib.dll` IDA pass (`MakeDirPath` `0x41ea4ec4` switch → root-name strings read from the raw module; `NFileHandlerProxy::Mount` `0x41ea1f18` RPC wrapper; `MountDirectory` `0x41ea52c8` = recursive wait helper, not the mount itself). Session closed after. Extract script `phaseA/ndev_table.py`.
