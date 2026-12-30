# Module report: `DIMManager.exe` (cluster content host, `\SD2\APL`)

**Status:** carved + first-pass analyzed (deep pass = W4)
**Buckets:** app-platform / media-graphics — **Present in:** `\SD2\APL` (FAT p3) — **not** in the ROM module banks
**Evidence base:** binary carved 2026-12-29 from the eMMC FAT p3 (1,575,936 B, sha256 `376dad3d…`; local `ihu-dump-analysis/fatout/DIMManager.exe`) + string/import analysis; OEM build-tree PDB *pointer* (verbatim) `C:\SPAIHU\M-CPU\ObjectCE700_ARM (ARMv7)Release\DIMManager\DIMManager\DIMManager.pdb` — sic, the missing separator and doubled project dir are the build system's; the `…(ARMv7)Release\…` quirk is identical in NEventWatcher's record. RSDS GUID `22609fc4-14a3-5347-a963-6607-6b1c88eb`, age 3 — **the PDB itself is not in the capture**: zero PDB stream magics (MSF 7.00 / 2.00 / `MCoffPdb`) across the whole eMMC image incl. deleted space, so no OEM symbols are recoverable from this dump (the GUID keys any future leak to this exact build). **First binary ever recovered from the closed APL app partition.**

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
- **Resources on FAT:** `/SD2/APL/RES/Navi/DIM_TBT/IMAGE`; Navi ships cluster/HUD TBT themes as `.symb` archives — `DIMTbT.symb` (11.0 MB), `DIMTbT_HUD-V43X.symb` (12.8 MB), `DIMTbT_LHUD.symb` (16.3 MB) — **byte-identical on both app banks (p2+p3)** (raw-carved, sha cross-checked 2026-12-29); `MapPanel.symb`/`GuideMapPanel.symb` sit at the p1 root. The opener is **HMIManager.exe** (UTF-16 `DIMTbT`/`.symb` strings; `Navi_Main.dll` also references `.symb`). Format: **custom container, not Symbian** — fully decoded 2026-12-30: 0x20-byte header + `N×u32` slot table + contiguous blobs + NUL-terminated ASCII name pool with **one entry per slot** (sparse — 7024 slots / 710 named in `DIMTbT.symb`, 246 / 195 in the small `Chart.symb` sample), entries like `Standard_TbT/Standard/ICON_NAVI_TBT_ARROWS__0000s_0005_left.bmp`, roundabout clock/anticlockwise sets, road-number plates; payloads are raw or RLE pixel streams (no embedded PNG/JPEG) → [`.symb` archive format](#symb-archive-format-fully-decoded) [analysis 2026-12-29: carve + format census; 2026-12-30: full reader-side decode].
- **APIX2 link (app side):** reads its parameters straight from APS — `GetAPIXTimeoutIHU` (`LocalConfig+0x108F9`), `GetAPIXRetryIHU` (`LocalConfig+0x8FB`), `GetAPIX_KEEPALIVETIMER/FREQUENCY`, `GetEnableAPIX2Log`; cluster variant flags `GetCombinedInstrument` (`CarConfig+0xBA7`), `GetHeadUpDisplay` (`CarConfig+0xBA8`) ([APS layout](aps-layout.md)). Kernel-side status: `NEventWatcher` exposes `DiagCtrlGetAPIX2Status()` → `IOControl(SYS_GET_INAP375T_STAT)` — the serializer/DES chip is **INAP375T**; no display/APIX driver exists in `Drivers` registry, so the serializer is OAL/early-boot territory ([driver registry](driver-registry.md) note).
- **Buses:** implements the DIM service face of IPILib (`IPI_DIMExtIF`, `IPI_DIMRequestEventReceiver`) + `IPI_Unknown*` receivers; `UICommonLib` (96 — FDB service base, registers in the HMI function DB); `NEventBaseLib` (18); `NDeviceLib`: `NSubCpuSystem::SendCmd` (commands to the SH core) and `NDiagSystem::DiagControlSync`; `EBLib` (input), `NStorageLib`, `WS2` (14 imports — purpose TBD, open).
- **Vehicle message plane:** appears as a receiver in the [community table](../vehicle-data.md#community-message-table): `8585 PeriodicSignal` broadcast, `DC83 DIMHWStatus`, `DC86 DIMStatus` (answer to `DC06`) — the DIM ECU itself participates in the VCPU-side message fabric, separate from the IHU zone channel.

### `.symb` archive format, fully decoded

2026-12-30 [analysis: reader-side IDA pass over `GraphicsLib.dll` + `UICommonLib.dll`, correlated against all six carved archives]. Loader chain: `UICommonLib!UI_SymbolRegistrator::Run` (`@0x42772148`) reads the file **except the name pool** (the range `[0, u32[4]+u32[5])`), bounds-checks `u32[2]+u32[3]+u32[4] ≤ filesize`, and hands the buffer to `NGraphicDevice::CreateAndSetUserSymbols` (`GraphicsLib @0x41b3469c`); decoding is lazy — per symbol, at first draw (slot getter `@0x41b5b024` → `NSymbolDrawInfo`, conversion builder `@0x41b5b3c0`, codec classes `NSymbolRLDecode4/8/16/24`).

**Header** (0x20 B, 8 × u32 LE):

| u32 | value | role |
|---|---|---|
| 0 | `0x20` | header size |
| 1 | `0xNNNN0482` | low u16 `0x482` — writer convention, **not validated at runtime**; high u16 = slot count `N` (rejects `N > 0xFFFF`) |
| 2 | `0x20` | slot-table offset |
| 3 | `4N` | slot-table size |
| 4 | `4N + 32` | "index" size; the `+32` is a legacy writer constant — **no index trailer is read by the decoder** (closes the earlier trailer speculation) |
| 5 | blob-region end − (4N + 32) | region bookkeeping; with u32[4] yields the name-pool offset — **not** a data offset |
| 6 | `u32[4] + u32[5]` | name-pool offset |
| 7 | EOF − u32[6] | name-pool size |

**Slot table** — `N × u32` at `0x20`: the value is the byte offset of the blob descriptor **relative to the table end** (`0x20 + 4N`); `0xFFFFFFFF` = empty slot. Blobs tile `[table end, name pool)` contiguously in ascending slot order, 4-byte-aligned starts; a blob's size is the gap to the next start (no per-blob size field).

**Name pool** — one NUL-terminated ASCII entry **per slot**; empty slots carry an empty string (verified: the named positions coincide with the valid-slot positions on every sample, e.g. 246 entries / 195 named in `Chart.symb`). The on-car load path never reads the pool — symbol references are by numeric slot id; the names are authoring metadata.

**Descriptor** (8 B): `u16 w` (must be ≡ 0 mod 8 — the runtime rejects otherwise), `u16 h`, `u8 nlayer` (0 → 1, clamped to 16), `u8 fmt` (low nibble = pixel kind, high nibble = codec), then two `u8` per-layer color-pair selectors (colA/colB indices into the active palette).

**Pixel kinds** (per-layer plane size): `0/3/4` 1-bpp plane (`w·h >> 3`), `1/6` 8-bpp palette index, `2/5` RGB565, `7` RGB24, and `8` = **alpha+color composite**: the on-disk payload is a **raw alpha plane** (`w·h` bytes, never compressed) followed by an RGB24 stream whose decoded size must be `3·w·h` (enforced at runtime); `nlayer` is forced to 1. The runtime expands kind 8 to `[alpha at stride 16·⌈w·h/16][RGBA32]` and replaces RGB word `0x000000` with the transparent key (`NTransColor`).

**Codecs** (`fmt` high nibble): `0` = raw; `1/2/3/4` = `NSymbolRLDecode4/8/16/24` — element size 4 bits / 1 / 2 / 3 bytes; stream = `u32 decoded_size`, then signed-byte tokens: `c ≥ 0` copies `c+1` literal elements, `c < 0` repeats the next element `1−c` times; `decoded_size mod elem` trailing bytes are copied raw. `Chart.symb` mixes kinds 0–5 with codecs 0/2/3; **every** DIMTbT / MapPanel / GuideMapPanel blob is kind 8 + codec 4 (raw alpha + RLE-24 color).

**Validated**: a bench unpacker accounts **100.00 % of bytes on all six archives** — header + table + blobs + names equal the file size exactly, zero offset collisions, and every RLE stream ends within ≤ 3 B (4-byte alignment padding) of the next blob start; TBT arrows round-trip to RGBA previews with correct alpha (local bench artifacts, not published).

**Repack invariants** (from the decode path + an in-memory patch-and-resplice test): no checksum, signature or magic verification exists anywhere on the read path — consistent with the site-wide [signature verdict](../store-install-chain.md). An editor only maintains bookkeeping: when a payload changes size, shift the subsequent slot descriptors by the delta and update `u32[5]/[6]/[7]`; keep blob starts 4-aligned and the tiling gap-free; keep `w ≡ 0 (mod 8)`; declare `3·w·h` in a kind-8 color stream.


## What homebrew could explore

1. **Zone content injection (most reachable):** the update protocol runs over FDB queues + IPI DIM events — both proven ACL-free at the transport level ([Security](../security.md#process-level-access)). A test app could register as an FDB service / subscribe the DIM domain and watch what HMIManager/Navi push at runtime; then attempt a minimal notification-item update. **Gate to verify at runtime: does the channel authenticate senders beyond name knowledge?** (FDB's 35-name server whitelist is the known friction — DIMManager registers *as a server*; whether third-party *clients* may post items is the open experiment.)
2. **FullAppScreen mode:** cluster takeover as a full-screen content source is what AA/CarPlay use; mode assignment flows through app-activation events (`IPI_ReplyAppActivateFin` imports). A homebrew app claiming full-app mode is the single most interesting cluster experiment — but expect arbitration by QtArbiter (`app-platform`).
3. **Gauge layout customization:** moving fuel/tach elements is a **DIM-ECU-side feature** — the IHU never draws or positions those needles. The DIM is diag-capable in its own right (`IPI_DiagReplyDiagCommandFromDIMEvent` proves it *sends* diag commands); layout persistence is presumably DIM-side. IHU-side levers are zones only.
4. **Physical layer:** frames go GLES → offscreen surface → GraphicsLib → APIX2 (INAP375T). `EnableAPIX2Log` + `GetEnableAPIXTrafficOnOBD` (diag) suggest Volvo's own link-tracing exists — worth triggering in a test build to capture the wire format.

## Open questions

1. **Theme write path** — themes live on the app-bank FATs (p2/p3); no homebrew lane is proven for writing files there (QtArbiter deploys elsewhere, VBFs write frame regions). Candidates to evaluate: the `MapUpdate` channel (OEM large-content delivery to Navi storage) and any theme re-read from user-writable storage — the gate for a community theme pack.

## Evidence log

- 2026-12-29 — carved from APL p3 (cycle-safe FAT walk); import/string census; zone vocabulary from HMIManager + initDB catalogs; APIX2/INAP375T link mapped; community-table cross-ref (DC83/DC86/8585).
- 2026-12-29 (follow-up) — theme `.symb` archives raw-carved from p2/p3 (cross-bank sha-identical) + p1 MapPanel themes; Symbian label retracted (custom container: 0x20 header, u16 0x482, sparse slot counts, plaintext name pool); opener = HMIManager.exe UTF-16 strings; payloads raw (no PNG/JPEG inside); slot mapping open (active pass).
- 2026-12-30 — `.symb` **fully decoded** (reader IDA pass: `UICommonLib!UI_SymbolRegistrator::Run` → `GraphicsLib!NGraphicDevice::CreateAndSetUserSymbols`; slot getter `@0x41b5b024`, lazy decode builder `@0x41b5b3c0`, codecs `NSymbolRLDecode4/8/16/24`): slot table at `0x20` with descriptor offsets relative to table end (`-1` = empty), blobs tile table-end → name pool 4-aligned, name pool is one entry per slot (names = authoring metadata, unread on device), kind 8 = raw alpha plane + RLE-24 RGB24 stream (`3·w·h` enforced), `w ≡ 0 (mod 8)`, `+32` = legacy constant (no trailer) — no checksums anywhere: repack is bookkeeping only. Byte-exact accounting on all six archives; arrows round-trip to RGBA (local). Corrects the earlier Chart counts to 246 slots / 195 names (241 miscounted empty pool entries). Module OQ 1 resolved.
