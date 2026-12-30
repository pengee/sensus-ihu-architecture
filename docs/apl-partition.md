# The APL Partition — the OEM App Suite

Evidence base: full inventory walk of FAT partition 3 (`\SD2`) of the QZ eMMC capture, 2026-12-29, with `tools/fatinv.py` (cycle-safe, LFN-tolerant; kept local like all extraction tooling). **1,309 files, 352 MiB.** This is the first complete enumeration of `\SD2\APL` — the partition that hosts every "app" on the unit, the one the store installs into and QtArbiter launches from.

**Extraction is trivially possible for all of it** (raw FAT32, carve by cluster chain). Six binaries already carved for analysis: `DIMManager.exe`, `Diag.exe`, `QtArbiter.exe`, `WLAN.exe`, `AndroidAuto.exe`, `InstallDataValidationLib.dll` (+ `OTAManager.exe`).

## Executables (APL root)

| Binary | Size | Role | Wave | Carved |
|---|---:|---|---|---|
| `QtArbiter.exe` | 4.3 MB | app/tile lifecycle arbiter (see [App Platform](app-platform.md)) | W4 | ☑ |
| `QtPreloader.exe` | 17 KB | Qt runtime pre-spawn | W4 | |
| `WatchDog.exe` | 9 KB | app watchdog | W4 | |
| `RSM.exe` | 354 KB | Resource Manager (`RESOURCE_MANAGER` IPI domain) | W4 | |
| `DIMManager.exe` | 1.5 MB | cluster content zones over APIX2 ([report](modules/DIMManager.md)) | W4 | ☑ |
| `IVIExtension.dll` | 527 KB | **release** Qt IVI extension (we previously had only debug copies — parity check owed) | W4 | |
| `Diag.exe` | 6.1 MB | diagnostics hub: UDS tunnel, sensor record, service history ([report](modules/Diag.md)) | W7 | ☑ |
| `OTAManager.exe` | 424 KB | OTA client | W7 | ☑ |
| `InstallDataValidationLib.dll` | 15 KB | update/install gate: `StartValidation`, `SwCompatibleCheck[ForOTA]`, `DeleteTrashFile` — **version-compat check, no crypto here** → the signature check lives elsewhere (FIM/OTAManager/Diag candidates) | W7 | ☑ |
| `FIM.exe` | 356 KB | **service-backend/telematics hub proxy** (`FIM_CmdClient`/`HubClient` TCP, `FIMSendChart` telemetry, encrypted NVM via UBIQ `SecureFileManagerLib`) — *not* an install manager ([correction](store-install-chain.md#corrections-forced-by-this-pass)) | ✔ W4 | |
| `HFDebugIF.exe` | 19 KB | engineering debug interface — small, high-value for W7 | W7 | |
| `MapUpdate.exe` | 2.2 MB | Navi map-data updates | W5 | |
| `AndroidAuto.exe` + `AndroidAutoAdapter.dll` | 1.7+1.2 MB | **official Android Auto receiver** (Google GAL/receiver-lib, 2020 build) — wired AOAP + mutual-TLS accessory auth; [report](modules/AndroidAuto.md) | ✔ W5 | ☑ |
| `WLAN.exe` | 506 KB | WLAN control — pure IPI client (radio is SH-side; confirms Moonlight Overdrive findings) | W5 | ☑ |
| `BT.exe` | 1.6 MB | Bluetooth app (`BTAPI4` client) | W5 | |
| `Telematics.exe` | 1.9 MB | PSIM modem manager | W5 | |
| `TEL.exe` | 1.6 MB | telephony app | W5 | |
| `Communication.exe` / `CommManager.exe` | 1.7/1.3 MB | phone-projection/connectivity stack | W5 | |
| `mdns.exe` | 301 KB | mDNS responder | W5 | |
| `UGW.exe` | 88 KB | Update Gateway — K2L/UDS-over-TCP endpoint (`RequestUds`/`TransferData`/`SecurityUnlock`) relaying workshop flashes into `IPI_Diag`; recovery-bank twin ([store chain](store-install-chain.md)) | ✔ W4 | |
| `Radio.exe` | 2.6 MB | FM/AM tuner app | W6 | |
| `DTV.exe` / `DTS.exe` | 2.6/1.2 MB | digital TV / radio tuners | W6 | |
| `Player.exe` | 7.8 MB | media player | W6 | |
| `DLNA.exe` | 768 KB | DLNA stack (receives `AD94 TotalDistance` per the [message table](vehicle-data.md#community-message-table)) | W6 | |
| `AMM.exe` | 376 KB | audio source manager | W6 | |
| `Messaging.exe` | 1.2 MB | SMS/notification center | W4 | |
| `Browser.exe` | 2.7 MB | web app | — | |
| `DiPO.exe` + `DiPOAdapter.dll` + `DipoClient.dll` | — | **Apple MFi screen mirroring** (AccessorySDK + `_airplay` + H264/HID plumbing) — W5 cross-tie to CarPlay work | ✔ W4 | |
| `ADB.exe` | 2.9 MB | **Address-Book Database** service (contact store, BT phonebook download, vCard/phonemes) — *not* Android Debug Bridge | ✔ W4 | |
| `FileCleaner.exe` | 88 KB | async bulk-delete service (`IPI_FileCleanerExtIF`) | ✔ W4 | |
| `TOM.exe` | 84 KB | **Tiny Output Manager** — audio output-path control on the Resona amp/DSP | ✔ W4 | |
| `customizedMalloc.dll` | 25 KB | WebKit `fastMalloc` shim overriding `malloc/free`; loaded only by the WebKit family (`WebKit/pthreads/icu/wceshunt`) | ✔ W4 | |

## Also on the partition

- **Full Qt 5 runtime** (`Qt/` — 114 files: `Qt5Core/Gui/Qml/Quick/Network/OpenGL/Multimedia/Location`, Qt Mobility ports `Qt0Contacts/Organizer/Versit`) — the Qt this platform runs is stock-ish 5.x ARM CE builds, useful for any port.
- **Resource tree** (1,087 files, ~219 MB): images/QML/fonts per app; Navi cluster/HUD themes `DIMTbT.symb`, `DIMTbT_HUD-V43X.symb`, `DIMTbT_LHUD.symb` (11–16 MB each). Despite the extension, **not Symbian**: a custom container (0x20-byte header, u16 magic `0x482`, sparse slot table, plaintext NUL-separated name pool — 710 named icon entries in `DIMTbT.symb`); **byte-identical copies live on both app banks (p2+p3)** — raw-carved + sha cross-checked 2026-12-29 → [DIMManager](modules/DIMManager.md).
- `MOST_ML_API.dll` — **MOST bus API on the M-CPU side** (optical network to amp/amps and other nodes) — W6/W7 lead.
- `NVCardParserLib.dll` — vCard parsing (phone sync).

## Method notes

Some LFN entries decode to garbage (drive-protect artifacts) — `fatinv.py` falls back to 8.3 names; directory cluster chains contain cycles, so both `chain()` and the walk are guarded. Root dir ≈ `\SD2\APL` (single garbled name). Same tool works on p1/p2/p4.

## Open questions (feeds backlog)

1. **RESOLVED 2026-12-29 (W4):** `ADB`/`TOM`/`DiPO`/`customizedMalloc` roles nailed with the full 61-binary import profile + carve set → generated [APL import map](modules/apl-imports.md) (`tools/apl_imports.py`).
2. Where is the actual **code-signature** check (InstallDataValidationLib is version-compat only)? FIM.exe / OTAManager.exe / UGW.exe candidates. *(W7)*
3. `ManifestFile.ini` files: per-app manifests were not visible at APL root — inside the resource tree or per-app dirs; locate and document. *(W4)*
4. Do release `IVIExtension.dll`/`QtVictoriaIF.dll` differ from the SDK `.def` files' surface? *(W4)*
