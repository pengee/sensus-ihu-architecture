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
- **Resources on FAT:** `/SD2/APL/RES/Navi/DIM_TBT/IMAGE`; Navi ships cluster/HUD TBT themes as `.symb` files on p3 — `DIMTbT.symb` (11.0 MB), `DIMTbT_HUD-V43X.symb` (12.8 MB), `DIMTbT_LHUD.symb` (16.3 MB) [carved listing].
- **APIX2 link (app side):** reads its parameters straight from APS — `GetAPIXTimeoutIHU` (`LocalConfig+0x108F9`), `GetAPIXRetryIHU` (`LocalConfig+0x8FB`), `GetAPIX_KEEPALIVETIMER/FREQUENCY`, `GetEnableAPIX2Log`; cluster variant flags `GetCombinedInstrument` (`CarConfig+0xBA7`), `GetHeadUpDisplay` (`CarConfig+0xBA8`) ([APS layout](aps-layout.md)). Kernel-side status: `NEventWatcher` exposes `DiagCtrlGetAPIX2Status()` → `IOControl(SYS_GET_INAP375T_STAT)` — the serializer/DES chip is **INAP375T**; no display/APIX driver exists in `Drivers` registry, so the serializer is OAL/early-boot territory ([driver registry](driver-registry.md) note).
- **Buses:** implements the DIM service face of IPILib (`IPI_DIMExtIF`, `IPI_DIMRequestEventReceiver`) + `IPI_Unknown*` receivers; `UICommonLib` (96 — FDB service base, registers in the HMI function DB); `NEventBaseLib` (18); `NDeviceLib`: `NSubCpuSystem::SendCmd` (commands to the SH core) and `NDiagSystem::DiagControlSync`; `EBLib` (input), `NStorageLib`, `WS2` (14 imports — purpose TBD, open).
- **Vehicle message plane:** appears as a receiver in the [community table](../vehicle-data.md#community-message-table): `8585 PeriodicSignal` broadcast, `DC83 DIMHWStatus`, `DC86 DIMStatus` (answer to `DC06`) — the DIM ECU itself participates in the VCPU-side message fabric, separate from the IHU zone channel.

## What homebrew could explore (the avenue, concretized)

1. **Zone content injection (most reachable):** the update protocol runs over FDB queues + IPI DIM events — both proven ACL-free at the transport level ([Security](../security.md#process-level-access)). A test app could register as an FDB service / subscribe the DIM domain and watch what HMIManager/Navi push at runtime; then attempt a minimal notification-item update. **Gate to verify at runtime: does the channel authenticate senders beyond name knowledge?** (FDB's 35-name server whitelist is the known friction — DIMManager registers *as a server*; whether third-party *clients* may post items is the open experiment.)
2. **FullAppScreen mode:** cluster takeover as a full-screen content source is what AA/CarPlay use; mode assignment flows through app-activation events (`IPI_ReplyAppActivateFin` imports). A homebrew app claiming full-app mode is the single most interesting cluster experiment — but expect arbitration by QtArbiter (`app-platform`).
3. **Gauge layout customization (what you asked):** moving fuel/tach elements is a **DIM-ECU-side feature** — the IHU never draws or positions those needles. The DIM is diag-capable in its own right (`IPI_DiagReplyDiagCommandFromDIMEvent` proves it *sends* diag commands); layout persistence is presumably DIM-side. IHU-side levers are zones only.
4. **Physical layer:** frames go GLES → offscreen surface → GraphicsLib → APIX2 (INAP375T). `EnableAPIX2Log` + `GetEnableAPIXTrafficOnOBD` (diag) suggest Volvo's own link-tracing exists — worth triggering in a test build to capture the wire format.

## Evidence log

- 2026-12-29 — carved from APL p3 (cycle-safe FAT walk); import/string census; zone vocabulary from HMIManager + initDB catalogs; APIX2/INAP375T link mapped; community-table cross-ref (DC83/DC86/8585).
