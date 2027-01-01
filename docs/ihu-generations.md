# IHU Generations — 3.0 / 3.1 / 3.2 for developers

Purpose: the community now builds for all three SPA-platform IHU generations, but **everything deep in this wiki is IHU 3.2** (our dump). This page is the cross-generation delta sheet: what is known to differ, how an app detects its generation at runtime, and which claims are verified vs community-reported vs unknown. Evidence tiers throughout — `[verified]` = our W1–W7 static passes on the 3.2 dump; `[field]` = measured on a car; `[community: …]` = cited community documentation; anything else is **unknown** and stays marked.

## TL;DR matrix

| | **IHU 3.0** | **IHU 3.1** | **IHU 3.2** |
|---|---|---|---|
| Vendor/build | Mitsubishi-made, swappable unit family [community: aoihu `RESEARCH.md`, spaycetech forum] | — same — | — same — [verified in dump: `C:\SPAIHU\M-CPU\…` source banners] |
| OS | WEC7, 9″ portrait, R-Car family [community: OpenIHU `carplay-fullscreen/README.md`] | WEC7 build **2824** - identical build number to 3.2 despite provably different stacks: build number is not a generation discriminator [community: rolandwunderlich, issue #4] | WEC7 **build 2824** [verified] |
| SoC (M-CPU) | "different chip" than 3.2 [community: ihu-emmc-dump README]; community reports an **ARM Cortex-A9-class** part — *exact part number pending source* | **Renesas R8A7790 (R-Car H2), quad Cortex-A15** - live kernel reads whose strings byte-match this dump's `nk.exe`; the 'early models are A9-class' reports do **not** describe 3.1 [community: rolandwunderlich, issue #4 → [§3.1 field report](#ihu-31-field-report-2026-12-31)] | **Renesas R-Car H2 (`r8a7790`), quad Cortex-A15** — `r8a7790` driver/hive strings [verified]; A15/quad per [community: OpenIHU `toolchain.md`, SensusProbe `platform_notes.md`] |
| Video decode (app path) | **no `libomxr_core.dll`** — a **second processor decodes**, reached via drivers **`VDP1:` + `CPM1:`**; **single client** (exclusive) [community: AA+ `docs/DETAILS.md`] | user-mode OMX lane works: SensusCarPlay unmodified, EGLImage import of OMX buffers passes its pixel check [community: rolandwunderlich, issue #4] — `VDP1:` remains 3.0-only | user-mode **`libomxr_core.dll`**, `OMX.RENESAS.VIDEO.DECODER.H264`, ≤1080p [community: AA+ `src/video.c`; OpenIHU] — `VDP1:` **absent** from the 3.2 image [verified negative, this pass] |
| DIM / cluster | Now-Playing **text lines accepted, picture NOT** [community: AA+ `docs/DETAILS.md`] | unknown | zone model incl. media images [verified: [DIMManager report](modules/DIMManager.md)] |
| Mics | analog, 3-concentric [community: aoihu `RESEARCH.md`] | analog [community: aoihu `RESEARCH.md`] | **digital**, 2-wire, plug B8/B9 [community: aoihu `RESEARCH.md`; spaycetech thread has part numbers] |
| Performance (third-party proxy) | slowest — a shipping CarPlay product claims 30 fps center / 24 fps DIM | grouped with 3.2 at 45/30 fps [community: ihudeployment product claims, relayed in aoihu `RESEARCH.md`] | 45/30 [community, same source] — "faster" also reported [community: aoihu] |
| RAM | unknown | **2,076 MB** - identical to 3.2's field value [community: rolandwunderlich, issue #4] | **2,076 MiB** [field: SensusProbe `platform_notes.md`] |
| GPU | unknown | PowerVR **Rogue** - `DDI_RGX.dll` present, `DDI_SGX.dll` absent; same generation as 3.2, different build (all four GPU-stack files differ in size) [community: rolandwunderlich, issue #4] | PowerVR **Rogue (RGX)** — proven (W6: `DDI_RGX.dll` Renesas DDK, no SGX libraries), user-mode **OpenGL ES 3.0** [verified: [media & graphics §GPU identity](media-graphics.md#gpu-identity-closes-oq15)] |
| eMMC tail layout | **FGHD sound bank + ANC variant table at `0x16C000000`** — a community owner reports both, structure-identical, from their 3.0 dump (container `FGFT` end differs per unit: `0x169190A900` vs our `0x16919440C`) [community: 3.0 dump owner, 2026-12-29] | unknown | [verified: hardware & storage](hardware-storage.md) |
| Dump/tool coverage | no **published** dump; **ihu-emmc-dump refuses it** (targets A15) [community: README] — but at least one private capture exists (the FGHD/ANC cross-check above) | no dump | **full eMMC/NOR dump** — this entire wiki [verified] |
| Homebrew | runs the same WEC7 ARMv7 binaries (see §ABI) — AA+ ships a separate **beta repo** for non-3.2 [community: AA+ README/DETAILS] | SensusCarPlay runs unmodified [community: rolandwunderlich, 2026-12-31] | everything demonstrated (SensNES/SensNES9X on-car) [field] |

## Runtime detection (the pattern AA+ actually uses)

No generation string/API was found in the 3.2 image — searches for `IhuGeneration`, `IHU 3.0`, foreign R-Car part numbers (`r8a7791/7778/7793`), `VDP1` return **zero hits in all 407+ modules and hives** [verified]: the 3.2 firmware carries no cross-generation shims, so **probe, don't parse**:

1. `LoadLibrary("libomxr_core.dll")` succeeds → 3.2-style user-mode OMX decoder lane.
2. Else `CreateFile("VDP1:")` → 3.0-style second-processor decoder lane (treat as **exclusive**: one client at a time — the car's own film playback collides [community: AA+]).
3. Neither → unknown generation (likely 3.1): degrade to CPU decode or refuse video features.
4. Correlate with `GlobalMemoryStatus` (RAM), `GetCurrentProcessorNumber` (cores), `GetSystemMetrics` (768×1024 portrait common) for logging — not for behavior [analysis: API availability; values on 3.0/3.1 unmeasured].

Update 2026-12-31: **3.1 answers probe 1** - user-mode OMX confirmed working on a live 3.1 [community: rolandwunderlich, issue #4]. The probe recipe stands: 3.0 is still open, and `GetVersionEx` is not a discriminator (build 2824 on both generations, over different stacks).

## Build/ABI guidance

- One binary line serves all three **if built to the oldest baseline**: the community toolchain compiles `-mcpu=cortex_a9` (SensusDoom `ihu/toolchain.py`, OpenIHU `toolchain.md`) — safe across A9-class and A15 parts. That baseline choice is the "A9" the community discussion refers to; it predates any confirmation of the 3.0's exact part.
- **Do not let a user-mode access violation be your test harness**: on-car, any AV **resets the whole IHU** (WatchDog) [field: SensusProbe `platform_notes.md`]. Wrong-ISA or bad-pointer bugs on 3.0/3.1 are unit-reset bugs, not crashes.
- NEON/floating-point: target the common vfp baseline; A15-only extensions must sit behind a runtime feature gate that has been **tested per generation**, and only 3.2 has been exercised by homebrew so far [field].

## Install chain across generations

The proven 3.2 chain (USB "Gracenote" VBF → `OTAManager` arbiter → `Diag.exe` writer — [store & install chain](store-install-chain.md)) is *assumed* common to 3.0/3.1 — the unit is field-swappable 3.0→3.2 with a VIDA market-certificate reload afterwards [community: spaycetech via aoihu `RESEARCH.md`], and the store serves per-generation packages via separate repo channels (AA+ beta repo) [community]. **None of the W4 chain internals (QtArbiter, manifest keys, whitelist) has been verified on 3.0/3.1** — treat every wiki page as 3.2-scoped until a second dump lands (OQ31).

## 3.2 cross-build drift (2026-12-31, community bench cross-check)

Everything above compares *generations*; this section compares **two builds of 3.2** - the first concrete second-source data anywhere on this page. The reporter of issue #3 (daifuku-labs) owns an IHU 3.2 JP-market 2020 S60 whose flash carries **two OS images**: the older side (inactive) built 2020-01-27, and a newer side built 2021-09-08 - most likely applied by a dealer update in Japan. Both sides were diffed **by export name** against this dump's regenerated `.def` files (be430ee):

| module | bench build | named exports | only in bench | only in dump |
|---|---|---|---|---|
| `IPILib.dll` | 2020-01-27 `acefd4c54307` | 11,280 | 0 | 0 |
| `IPILib.dll` | 2021-09-08 `c751305fae33` | 11,327 | 47 | 0 |
| `NDeviceLib.dll` | 2020-01-27 `4d364ffc6c41` | 9,497 | 52 | 4 |
| `NDeviceLib.dll` | 2021-09-08 `57bb4a72ea8a` | 9,497 | 52 | 4 |

Every count and both name sets were re-verified against this dump's defs on 2026-12-31: all 47 IPILib-only names are absent here, all 52 NDeviceLib-only names are absent here, all 4 dump-only names are present, and 9,449 - 4 + 52 = 9,497 closes [verified].

**IPILib - sibling builds, then one new family.** The 2020 bench build exports **exactly** the same 11,280 names as this dump despite different file hashes: one export surface, two separate builds. The sibling-build hypothesis (reporter's): their `AndroidAuto.exe` links at 2020-01-27 **19:25 UTC**, ours at **19:34:59 UTC** the same day with identical file size - plausibly different market/variant builds of one source revision; unproven, and labelled as such. Our side of the claim is verified here: PE timestamp `1580153699` = 2020-01-27 19:34:59 UTC, file 1,719,808 B [field: theirs / verified: ours]. The 2021 build adds **exactly one family: `IPI_CamEvRecv`** - 8 classes (singleton, `ExtIF`, message parser, request/reply/receiver pairs) and one sender function, `NotifyCameraActivationEvent(int)` [verified absent here]. In the same 2021 build their `HMIManager.exe` gains `PAC360KR` camera classes and `CamEvRecv.exe` gains strings such as `Enter Backing Event Korea` - Korean-market rear/surround-camera support. Cross-checked against this dump: zero hits for `Korea` / `PAC360KR` / `NotifyCameraActivation` in `CamEvRecv.exe` and `HMIManager.exe`, while our `HMIManager.exe` already carries the region-suffixed family `PAC360` / `PAC360_JP` - KR joined the suffix list later [verified] → [media & graphics §Camera](media-graphics.md#camera-rear-view-closes-most-of-oq25). For app developers this means **a camera-activation surface exists on the IPI bus in later 3.2 builds** and not in this dump's.

**NDeviceLib - the iPod/CarPlay accessory plane grew.** The bench's two images export **identical** NDeviceLib name sets (both 9,497 - this module did not drift across their dealer update), and both differ from our 9,449 by the same 56 names:

- **+52 on the bench builds**, mostly one cluster: External Accessory sessions for iPhone/iPod - 4 new classes (`NIPodEASessionDataMessage`, `NIPodEASessionSendDataMessage`, `NIPodEASessionSendDataParam`, `NIPodEASessionStatusMessage`), 3 virtual callbacks on `NIPodEventCallback` (`OnEASessionDataEvent` / `OnEASessionSendDataEvent` / `OnEASessionStatusEvent`), the submit call `NIPodSystemApdh::EASessionSendData`, plus their accessors; and on `NIPodIAppInfo`, **`MatchAction` and `SupportsCarPlay`** (get/set pairs). A per-app `SupportsCarPlay` flag in the accessory-management vocabulary fits the CarPlay-gated role-switch chain documented here → [USB stack §HID verdict & iPod lane](usb-stack.md#hid-verdict-why-there-is-no-gamepad-lane).
- **-4 on the bench builds**: our `NIPodIAppInfo` `NotInstApliSetting` family (get/set + `NIPOD_NOT_INST_APLI_SETTING_MINUS/OVER` constants) is gone from **both** bench images. Since their 2020 side already lacks it, this half of the delta is a **market-branch** difference, not a time drift [verified from name sets].

**Caveats (the reporter's own, and correct):** this is the **name plane only** - an export diff is not a code diff. A missing name does not prove the feature is absent from the binary (it can exist un-exported), and an identical name does not prove identical behavior.

**Development guidance:** build against the **intersection** (this dump's surface, which the store toolchain uses) and `GetProcAddress`-probe anything build-dependent before calling it - `IPI_CamEvRecv` and `NIPodEASession*` in particular.

**A/B note:** the bench unit physically carries the old and new images side by side with the older one inactive - an independent second confirmation of the A/B bank model next to this dump's own RAMIMAGE/RAMIMAGE2 + SWDL banks → [boot & OS](boot-os.md).

## IHU 3.1 field report (2026-12-31)

The first live hardware read from any non-3.2 generation. rolandwunderlich (issue #4) read a **2018 XC90 (built February 2018; homebrew tooling identifies it as IHU 3.1)** with a small read-only app using documented WinCE APIs - no other process opened, nothing changed:

| read with | answer |
|---|---|
| `KernelIoControl(IOCTL_PROCESSOR_INFORMATION)` | vendor `Renesas Electronics`, name `R8A7790`, core `Cortex-A15` |
| `SystemParametersInfo(SPI_GETPLATFORMTYPE)` | `RTP0RC7790SEB00010S` |
| `SystemParametersInfo(SPI_GETOEMINFO)` | `Renesas Electronics RTP0RC7790SEB00010S` |
| `GetSystemInfo` | 4 cores, architecture 5, level 7, revision 2 |
| `GetVersionEx` | WEC7.0 build **2824** |
| `GlobalMemoryStatus` | 2,076 MB |

**Verdict: 3.1 ships the same silicon as 3.2** - Renesas R-Car H2 (`R8A7790`), quad Cortex-A15, 2,076 MB. The "early models are A9-class" community reports do not describe 3.1; whether 3.0 differs is still open, and the community toolchain's `-mcpu=cortex_a9` floor remains the right build baseline regardless.

Cross-checks against this dump, same pass:

- **Kernel identity strings, byte-for-byte.** The extracted banks include the OS kernel itself (`nk.exe`), and its data holds `Cortex-A15`, `R8A7790` and `Renesas Electronics RTP0RC7790SEB00010S` in UTF-16 (around `0x9830`-`0x9880`) - exactly the values the reporter's 3.1 kernel returned through `IOCTL_PROCESSOR_INFORMATION` / `SPI_GETPLATFORMTYPE` / `SPI_GETOEMINFO` [verified: ours / community: their read]. These are OAL identity constants, so shared strings do not prove a shared kernel build - but they do tie both generations to the same board support package.
- **`GetSystemInfo` four-for-four.** Our own unit's SensusProbe census reports architecture 5 / level 7 / revision 2 / 4 processors [field: `sensusprobe-20261225-225022-QF/inventory.txt`] - identical to the reporter's values, one generation apart.
- **GPU: same generation, different build.** `DDI_RGX.dll` present and `DDI_SGX.dll` absent on both (our SGX-zero matches W6), but all four of their `\Windows` GPU-stack files differ in size from ours - `DDI_RGX` 557,056 vs 541,184, `wsegl_usermem` 24,576 vs 13,312, `libGLESv2` 634,880 vs 617,984, `libegl` 20,480 vs 9,216 - so their unit is not running our image, and the Rogue lane predates it here.
- **Build number is not a discriminator.** Both report WEC7 build 2824 across provably different stacks: the number identifies the OS release family, not the head-unit generation. Apps that need the generation must keep probing (above).

Behavioral evidence from the reporter: SensusCarPlay runs **unchanged** on the unit, and its EGLImage import of OMX buffers passes the app's own pixel check - so 3.1 carries the user-mode OMX decode lane (probe 1 in §detection), not the `VDP1:` second-processor path reported for 3.0.

**Limits kept (the reporter's own):** one car; the kernel left clock speed, catalogue number and instruction set empty (our kernel carries the name strings, so that gap is kernel policy on both sides, not missing strings - hunt them in a software-release string instead); no eMMC read, unit not opened. The 3.1 column entries are `[community]`-tagged until a second unit corroborates.

## Open questions (this page's backlog)

1. **Exact 3.0 SoC part number** — community reports Cortex-A9-class; needs a source (forum thread/parts photo/service doc) before we print a part.
2. **3.1 internals** — RESOLVED 2026-12-31 by a live single-unit read → [§3.1 field report](#ihu-31-field-report-2026-12-31). Residuals: corroboration on a second 3.1 unit; clock speed / catalogue number / instruction set came back empty from the kernel - hunt them in a software-release string instead.
3. Capture dumps for 3.0/3.1 (extends OQ31): the wiki's storage/boot/IPC/vehicle pages would gain a per-generation delta column; `ihu-emmc-dump` needs an A9 build.
4. Do the install-chain processes exist on 3.0/3.1 (`QtArbiter.exe` presence, `ManifestFile.ini` handling)? Cheap first check once any 3.0 filesystem capture exists.
5. DIM lane on 3.1; mic route per generation (analog vs digital) for voice-feature apps.
6. Build coverage of the late surfaces: do all post-2020 3.2 dealer builds (all markets) export `IPI_CamEvRecv` / `NIPodEASession*`, and does the camera-activation sender respond on a patched unit? Decides whether either graduates from 'later build' to '3.2' (needs a third image or a car test).

## Evidence log (dated, append-only)

- 2026-12-29 — page created (community request for a cross-generation developer sheet). Verified-this-pass: `r8a7790` strings in 3.2 (felic/Celan Ethernet drivers + hives); **zero** cross-generation tokens in the 3.2 bank (`IHU3.0`, `IhuGeneration`, `VDP1`, foreign R-Car parts — both encodings); `VDP1:` absence consistent with AA+'s 3.0-only decoder. All generation-history facts cited to: AA+ `docs/DETAILS.md`, ihu-emmc-dump README, aoihu `RESEARCH.md` (citing spaycetech forums), OpenIHU `carplay-fullscreen/README.md`, SensusProbe `platform_notes.md`.
- 2026-12-30 — **Phase B inference audit**: this page's [verified] footing re-checked by a raw-file rescan (548 files: full module bank + `boot/default/user` hives, ASCII + UTF-16LE) — `r8a7790` confirmed in `celan_felic_r8a7790.dll` + `veim.dll` + `default.hv`; `SPAIHU` build banners in 47 modules; foreign tokens `r8a7791/r8a7778/r8a7793`, `IhuGeneration`, `IHU3.0`, `IHU 3.0`, `VDP1` — zero hits. The `-mcpu=cortex_a9` ABI baseline additionally verified directly against the SensusDoom toolchain (line 80: `-target thumb-windows-msvc -mcpu=cortex_a9`). No claim on this page required downgrading; one typo fixed (coverage row `FBHD` → `FGHD`).
- 2026-12-31 - **§3.2 cross-build drift** added from the issue #3 comparison (credit daifuku-labs): two-image JP bench (2020-01-27 inactive + 2021-09-08, likely dealer update) diffed by export name against be430ee defs; every count/name-set claim re-verified against our defs + dump - sibling-build link time (19:34:59 UTC), `Korea`/`PAC360KR`/`NotifyCameraActivation` zero-hits, `PAC360`/`PAC360_JP` positive, 9449-4+52=9497 all confirmed.
- 2026-12-31 - **§IHU 3.1 field report** (issue #4, credit rolandwunderlich): live reads from a Feb-2018 XC90 identify 3.1 as quad Cortex-A15 R-Car H2, 2,076 MB, build 2824, Rogue GPU. Cross-checked: kernel identity strings byte-match our `nk.exe` (Cortex-A15 / R8A7790 / RTP0RC7790SEB00010S, UTF-16 ~0x9830-0x9880); our unit's SensusProbe census matches their GetSystemInfo 4/4; `DDI_SGX.dll` absent both sides; all four GPU-stack file sizes differ (same generation, different build); 3.1 matrix column filled, detection + backlog item 2 updated.
