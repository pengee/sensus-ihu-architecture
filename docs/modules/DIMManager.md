# Module report: `DIMManager.exe` (cluster content host, `\SD2\APL`)

**Status:** carved + first-pass analyzed (deep pass = W4)
**Buckets:** app-platform / media-graphics — **Present in:** `\SD2\APL` (FAT p3) — **not** in the ROM module banks
**Evidence base:** binary carved 2026-12-29 from the eMMC FAT p3 (1,575,936 B, sha256 `376dad3d…`; local `ihu-dump-analysis/fatout/DIMManager.exe`) + string/import analysis; OEM PDB `C:\SPAIHU\M-CPU\ObjectCE700_ARM (ARMv7)\Release\DIMManager\DIMManager.pdb`. **First binary ever recovered from the closed APL app partition.**

## Role

The IHU-side host for the **DIM (Driver Information Module — the digital cluster)**: it composes *content zones* for the driver display and owns the app-side of the **APIX2** serial display link. Crucially, it is a **zone compositor, not the gauge renderer**: no RPM/gauge/speed strings, no vehicle-signal subscriptions — the base instruments are drawn by the DIM's own ECU. The IHU fills the zones.

## The zone model (protocol vocabulary) [analysis: HMIManager + initDB `cDIMMANAGER_*` catalogs]

- **Content zones:** `FULL_APPSCREEN_UPDATE` (whole-screen app content; note: the Android Auto stack contributes DIM **media metadata only** — `NOTIFY_DIM_MEDIA_INFO_UPDATE_EVENT` — the cluster-video lane is HMIManager-side and unproven, see [AndroidAuto report](AndroidAuto.md)), `ITEM_UPDATE`, `NOTIFICATION_UPDATE` (per-source: NAVI low/next, TEL/SMS/Speech/NextSong/Entertainment/Telematics/iOS…), `SOUND_AREA`, `TBT_AREA` (turn-by-turn), `HITLIST` (selectable/touch items).
- **Presentation config:** `ALIGNMENT` (incl. CENTER), `SCREENSIZE`, `TRUNCATION`, `SELECTABLE_ITEM`, per-zone `*_CONFIGURATION_ITEM_TYPE` constants — items are positioned/styled at **runtime** via these update messages, not baked into an image.
- **Session & link:** `DIM_SERVICE_ID`/`DIM_SERVICE_VERSION` handshake (`INVALID_VERSION`, `SESSION_NOT_FOUND`, `REQUEST_TIMED_OUT`, `INVALID_FINGER_PRINT` result codes), `CONNECT_STATE = DEAD|ALIVE` keepalive, `SEND_RESULT`, `OPERATION_ID`.
- **Keys/pad:** `DIMRESPONSE_KEY` (`NOBTN`, `BTNR1..3`…), `KEY_BINDING_ACTION/CHECK`, `SWS_BUTTON_ACTION` (steering-wheel switch routing), `PTT_USABLE_STATE`, `APPCLEAR_BUTTON`.
- **Variants:** `DIMMANAGER_HUD` (same pipeline feeds an HUD), `IHU_LEVEL`, `FULLFEATURE_STATE`, `MARKET_INFO`.

UI assets are Cascades-style packages referenced by `HMIManager`: `DIM/Main.csc`, `DIM/FullAppScreen/{NAVI,SOURCE,TEL}_Full…`, `DIM/Notification/*`, `DIM/SoundArea/SoundArea.csc`, `DIM/TbTArea/TbTArea.csc` [analysis: URL-encoded resource strings]. **No `.csc` file exists on any FAT partition** — UTF-16 LFN sweep over p1–p4, zero hits (2026-12-29): the paths are URI-level constructs resolved against packaged resources, not files; the on-car cluster artwork we do hold is Navi's `.symb` themes (below). And nothing cluster-related was truncated out of the capture either — all four FAT partitions are fully present (hardware-storage coverage measurement); the gauge renderer's own firmware simply lives on the cluster board's MCU, never on the IHU's eMMC/NOR (W7 APX census: negative).

## Internals [analysis: imports + strings]

- **Renderer:** `GraphicsLib.dll` (99 imports) + GLES textures (`NGLESObject::glTexImage2D/glDrawArrays`), `NOffscreenSurface::Create/Render2DCanvas/GetFB`, image pipeline `NBitmap/NPng/NJpeg/NImageConvert`, `FontLib`. Frames reach the panel via the graphics stack → **APIX2 serializer** (below).
- **Resources on FAT:** `/SD2/APL/RES/Navi/DIM_TBT/IMAGE`; Navi ships cluster/HUD TBT themes as `.symb` archives — `DIMTbT.symb` (11.0 MB), `DIMTbT_HUD-V43X.symb` (12.8 MB), `DIMTbT_LHUD.symb` (16.3 MB) — **byte-identical on both app banks (p2+p3)** (raw-carved, sha cross-checked 2026-12-29); `MapPanel.symb`/`GuideMapPanel.symb` sit at the p1 root. The opener is **HMIManager.exe** (UTF-16 `DIMTbT`/`.symb` strings; `Navi_Main.dll` also references `.symb`). Format: **custom container, not Symbian** — 0x20-byte header (u16 magic `0x482`, sparse slot counts: 7024 slots vs 710 names in `DIMTbT.symb`, 246 vs 241 in the small `Chart.symb` sample), index region, NUL-separated ASCII name pool at the tail with entries like `Standard_TbT/Standard/ICON_NAVI_TBT_ARROWS__0000s_0005_left.bmp`, roundabout clock/anticlockwise sets, road-number plates. Payloads are raw pixel data (no embedded PNG/JPEG); slot-record → blob mapping and the pixel/alpha format are **open** (reader-side pass in progress) [analysis 2026-12-29: carve + format census].
- **APIX2 link (app side):** reads its parameters straight from APS — `GetAPIXTimeoutIHU` (`LocalConfig+0x108F9`), `GetAPIXRetryIHU` (`LocalConfig+0x8FB`), `GetAPIX_KEEPALIVETIMER/FREQUENCY`, `GetEnableAPIX2Log`; cluster variant flags `GetCombinedInstrument` (`CarConfig+0xBA7`), `GetHeadUpDisplay` (`CarConfig+0xBA8`) ([APS layout](aps-layout.md)). Kernel-side status: `NEventWatcher` exposes `DiagCtrlGetAPIX2Status()` → `IOControl(SYS_GET_INAP375T_STAT)` — the serializer/DES chip is **INAP375T**; no display/APIX driver exists in `Drivers` registry, so the serializer is OAL/early-boot territory ([driver registry](driver-registry.md) note).
- **Buses:** implements the DIM service face of IPILib (`IPI_DIMExtIF`, `IPI_DIMRequestEventReceiver`) + `IPI_Unknown*` receivers; `UICommonLib` (96 — FDB service base, registers in the HMI function DB); `NEventBaseLib` (18); `NDeviceLib`: `NSubCpuSystem::SendCmd` (commands to the SH core) and `NDiagSystem::DiagControlSync`; `EBLib` (input), `NStorageLib`, `WS2` (14 imports — purpose TBD, open).
- **Vehicle message plane:** appears as a receiver in the [community table](../vehicle-data.md#community-message-table): `8585 PeriodicSignal` broadcast, `DC83 DIMHWStatus`, `DC86 DIMStatus` (answer to `DC06`) — the DIM ECU itself participates in the VCPU-side message fabric, separate from the IHU zone channel.

## What homebrew could explore (the avenue, concretized)

1. **Zone content injection (most reachable):** the update protocol runs over FDB queues + IPI DIM events — both proven ACL-free at the transport level ([Security](../security.md#process-level-access)). A test app could register as an FDB service / subscribe the DIM domain and watch what HMIManager/Navi push at runtime; then attempt a minimal notification-item update. **Gate to verify at runtime: does the channel authenticate senders beyond name knowledge?** (FDB's 35-name server whitelist is the known friction — DIMManager registers *as a server*; whether third-party *clients* may post items is the open experiment.)
2. **FullAppScreen mode:** cluster takeover as a full-screen content source is what AA/CarPlay use; mode assignment flows through app-activation events (`IPI_ReplyAppActivateFin` imports). A homebrew app claiming full-app mode is the single most interesting cluster experiment — but expect arbitration by QtArbiter (`app-platform`).
3. **Gauge layout customization (what you asked):** moving fuel/tach elements is a **DIM-ECU-side feature** — the IHU never draws or positions those needles. The DIM is diag-capable in its own right (`IPI_DiagReplyDiagCommandFromDIMEvent` proves it *sends* diag commands); layout persistence is presumably DIM-side. IHU-side levers are zones only.
4. **Physical layer:** frames go GLES → offscreen surface → GraphicsLib → APIX2 (INAP375T). `EnableAPIX2Log` + `GetEnableAPIXTrafficOnOBD` (diag) suggest Volvo's own link-tracing exists — worth triggering in a test build to capture the wire format.

## Open questions

1. **`.symb` slot-record layout + pixel format** — header/sparse-slots/name-pool mapped; the slot → (offset, size, w, h, format) mapping is under active analysis via the reader (`HMIManager.exe`). Blocks unpack/repack tooling.
2. **Theme write path** — themes live on the app-bank FATs (p2/p3); no homebrew lane is proven for writing files there (QtArbiter deploys elsewhere, VBFs write frame regions). Candidates to evaluate: the `MapUpdate` channel (OEM large-content delivery to Navi storage) and any theme re-read from user-writable storage — the gate for a community theme pack.

## Evidence log

- 2026-12-29 — carved from APL p3 (cycle-safe FAT walk); import/string census; zone vocabulary from HMIManager + initDB catalogs; APIX2/INAP375T link mapped; community-table cross-ref (DC83/DC86/8585).
- 2026-12-29 (follow-up) — theme `.symb` archives raw-carved from p2/p3 (cross-bank sha-identical) + p1 MapPanel themes; Symbian label retracted (custom container: 0x20 header, u16 0x482, sparse slot counts, plaintext name pool); opener = HMIManager.exe UTF-16 strings; payloads raw (no PNG/JPEG inside); slot mapping open (active pass).
