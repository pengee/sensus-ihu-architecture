# App Platform & HMI

Evidence base: OpenIHU / sensus-sdk / SensusProbe field docs, cross-checked against module exports (3.2). **Status: cross-linked — deepening planned as wave W4.** This page indexes how software gets onto the unit and runs; it deliberately links out instead of duplicating the excellent community SDK docs.

## Two app kinds

| | Qt tile apps | Native WEC7 apps |
|---|---|---|
| Runtime | `QtArbiter.exe` runs packages in `\HDD3\Qt\0x<PkgID>\` | plain EXE (autostart-hook technique) |
| UI | QtQuick 2.0 / Qt 5.1 tiles in the HMI grid | own topmost window (cannot register as HMI screen — FDB client whitelist, see [IPC & Buses](ipc-buses.md#hmi-fdb-lane)) |
| SDK | [OpenIHU SDK](https://github.com/pengee/OpenIHU) (`sdk/`), [sensus-sdk](https://github.com/sls13n/sensus-sdk) recon, [Sasdallas CMake SDK](https://github.com/sasdallas/Sensus) | OpenIHU clang/lld toolchain docs |
| Keys | steering-wheel keys via QtArbiter (`NTF_notifyKeyEvent`) | touch only, no wheel keys |

[community: OpenIHU `sdk/docs/qt-apps.md`, `native-apps.md`, `toolchain.md`; system-notes]

## Package format essentials

- Tile package: zip with `ManifestFile.ini` (**UTF-16LE with BOM**), `app\` payload; PackageID conventions 0x50–0xFF homebrew range / `0x4F49xxxx` style part numbers [community: OpenIHU qt-apps; sensus-sdk `Reconstructed_SDK_Documentation.md`]
- `SpaApplicationViewer` + `HmiShellBridge` SPA shim behavior: sensus-sdk `Shared_SPA_SDK_Runtime.md` [community]
- Deployed apps also land via the store lane: `\HDD3\Qt\0x<PkgID>\app` + icons in `\SD\Qt\APPICON` (see `deploy-vbf.py` in community tooling)

## Install channels (proven)

1. **USB "Gracenote update" VBF** — one VBF at FAT32 stick root; part-number version letters must increase monotonically; ~4–5 min lock period [field: SensusProbe/SensusDoom practice; community: SensusDoom README]
2. **Homebrew store** (`aaayd/SPAppstore`): repo of `spappstore.json` + packaged VBFs, installed OTA from the unit [community]
3. **DoIP/UDS flasher** — `ecu_address` as UDS CAN ID (e.g. 0x1201), 0x27 unlock; community tooling (OrBit/DSA class) [community: aoihu `updates/vbf-ihu-install.md`]

VBF container: block framing + CRC16-CCITT/CRC-32 [community: OpenIHU `deployment.md`]; 0x10 payload codec solved as **Okumura LZSS EI=10/EJ=4** [community: aoihu `updates/vbf-0x10-codec.md`].

## Field-hazard notes

- `fsdmgr` dispatches `ReadFile` on store handles into `DismountStore` — careless store-handle reads **reset the unit**; retractions and root cause on file [field: SensusProbe `analysis_store_dispatch_20261226.md`]
- Audio-video watchdog: certain AV paths reset (3.2) [field: SensusProbe `platform_notes.md`]

## Where the vehicle data goes for apps

See [Vehicle Data Plane](vehicle-data.md) §2–3: Qt apps use QIVI/QVICIF; native apps can read `APS_SharedMem*` regions. HMI-registered screens are closed to new process names — tiles or own-window are the lanes.

## Breaking the APL partition open (2026-12-29)

`\SD2\APL` (FAT p3) has never been enumerated statically — until a cycle-safe FAT walk (2026-12-29) recovered **the entire OEM app suite**: 34 executables + full Qt 5 runtime, 352 MiB, all carvable. See the inventory: **[APL App Suite](apl-partition.md)** (`QtArbiter.exe`, `Diag.exe`, `AndroidAuto.exe`, `WLAN.exe`, `DIMManager.exe` [dossier](modules/DIMManager.md) already carved). Remaining for W4: import-graph pass over the carved set + `ManifestFile.ini` hunt.

## Open questions

1. QtArbiter package validation rules (signature? path sanity?) — W4.
2. IVIExtension widget-state handshake details beyond qt-apps.md — W4.
3. Store (`SPAppstore`) dispatch internals on-unit — W4.
4. APL full inventory + import graph (walk works now — DIMManager proof) — W4.
5. DIM zone channel: do FDB/IPI DIM update queues authenticate senders, or only filter FDB *server registrations*? (cluster-content experiment — [DIMManager](modules/DIMManager.md)) — runtime.
