# IHU Generations — 3.0 / 3.1 / 3.2 for developers

Purpose: the community now builds for all three SPA-platform IHU generations, but **everything deep in this wiki is IHU 3.2** (our dump). This page is the cross-generation delta sheet: what is known to differ, how an app detects its generation at runtime, and which claims are verified vs community-reported vs unknown. Evidence tiers throughout — `[verified]` = our W1–W7 static passes on the 3.2 dump; `[field]` = measured on a car; `[community: …]` = cited community documentation; anything else is **unknown** and stays marked.

## TL;DR matrix

| | **IHU 3.0** | **IHU 3.1** | **IHU 3.2** |
|---|---|---|---|
| Vendor/build | Mitsubishi-made, swappable unit family [community: aoihu `RESEARCH.md`, spaycetech forum] | — same — | — same — [verified in dump: `C:\SPAIHU\M-CPU\…` source banners] |
| OS | WEC7, 9″ portrait, R-Car family [community: OpenIHU `carplay-fullscreen/README.md`] | unknown (assumed same OS line) | WEC7 **build 2824** [verified] |
| SoC (M-CPU) | "different chip" than 3.2 [community: ihu-emmc-dump README]; community reports an **ARM Cortex-A9-class** part — *exact part number pending source* | **internals unknown** [community: AA+ `docs/DETAILS.md`: "What a 3.1 has inside is not known"] | **Renesas R-Car H2 (`r8a7790`), quad Cortex-A15** — `r8a7790` driver/hive strings [verified]; A15/quad per [community: OpenIHU `toolchain.md`, SensusProbe `platform_notes.md`] |
| Video decode (app path) | **no `libomxr_core.dll`** — a **second processor decodes**, reached via drivers **`VDP1:` + `CPM1:`**; **single client** (exclusive) [community: AA+ `docs/DETAILS.md`] | unknown — apps probe (see §detection) | user-mode **`libomxr_core.dll`**, `OMX.RENESAS.VIDEO.DECODER.H264`, ≤1080p [community: AA+ `src/video.c`; OpenIHU] — `VDP1:` **absent** from the 3.2 image [verified negative, this pass] |
| DIM / cluster | Now-Playing **text lines accepted, picture NOT** [community: AA+ `docs/DETAILS.md`] | unknown | zone model incl. media images [verified: [DIMManager report](modules/DIMManager.md)] |
| Mics | analog, 3-concentric [community: aoihu `RESEARCH.md`] | analog [community: aoihu `RESEARCH.md`] | **digital**, 2-wire, plug B8/B9 [community: aoihu `RESEARCH.md`; spaycetech thread has part numbers] |
| Performance (third-party proxy) | slowest — a shipping CarPlay product claims 30 fps center / 24 fps DIM | grouped with 3.2 at 45/30 fps [community: ihudeployment product claims, relayed in aoihu `RESEARCH.md`] | 45/30 [community, same source] — "faster" also reported [community: aoihu] |
| RAM | unknown | unknown | **2,076 MiB** [field: SensusProbe `platform_notes.md`] |
| GPU | unknown | unknown | PowerVR **Rogue (RGX)** — proven (W6: `DDI_RGX.dll` Renesas DDK, no SGX libraries), user-mode **OpenGL ES 3.0** [verified: [media & graphics §GPU identity](media-graphics.md#gpu-identity-closes-oq15)] |
| eMMC tail layout | **FGHD sound bank + ANC variant table at `0x16C000000`** — a community owner reports both, structure-identical, from their 3.0 dump (container `FGFT` end differs per unit: `0x169190A900` vs our `0x16919440C`) [community: 3.0 dump owner, 2026-12-29] | unknown | [verified: hardware & storage](hardware-storage.md) |
| Dump/tool coverage | no **published** dump; **ihu-emmc-dump refuses it** (targets A15) [community: README] — but at least one private capture exists (the FGHD/ANC cross-check above) | no dump | **full eMMC/NOR dump** — this entire wiki [verified] |
| Homebrew | runs the same WEC7 ARMv7 binaries (see §ABI) — AA+ ships a separate **beta repo** for non-3.2 [community: AA+ README/DETAILS] | same lane, untested | everything demonstrated (SensNES/SensNES9X on-car) [field] |

## Runtime detection (the pattern AA+ actually uses)

No generation string/API was found in the 3.2 image — searches for `IhuGeneration`, `IHU 3.0`, foreign R-Car part numbers (`r8a7791/7778/7793`), `VDP1` return **zero hits in all 407+ modules and hives** [verified]: the 3.2 firmware carries no cross-generation shims, so **probe, don't parse**:

1. `LoadLibrary("libomxr_core.dll")` succeeds → 3.2-style user-mode OMX decoder lane.
2. Else `CreateFile("VDP1:")` → 3.0-style second-processor decoder lane (treat as **exclusive**: one client at a time — the car's own film playback collides [community: AA+]).
3. Neither → unknown generation (likely 3.1): degrade to CPU decode or refuse video features.
4. Correlate with `GlobalMemoryStatus` (RAM), `GetCurrentProcessorNumber` (cores), `GetSystemMetrics` (768×1024 portrait common) for logging — not for behavior [analysis: API availability; values on 3.0/3.1 unmeasured].

## Build/ABI guidance

- One binary line serves all three **if built to the oldest baseline**: the community toolchain compiles `-mcpu=cortex_a9` (SensusDoom `ihu/toolchain.py`, OpenIHU `toolchain.md`) — safe across A9-class and A15 parts. That baseline choice is the "A9" the community discussion refers to; it predates any confirmation of the 3.0's exact part.
- **Do not let a user-mode access violation be your test harness**: on-car, any AV **resets the whole IHU** (WatchDog) [field: SensusProbe `platform_notes.md`]. Wrong-ISA or bad-pointer bugs on 3.0/3.1 are unit-reset bugs, not crashes.
- NEON/floating-point: target the common vfp baseline; A15-only extensions must sit behind a runtime feature gate that has been **tested per generation**, and only 3.2 has been exercised by homebrew so far [field].

## Install chain across generations

The proven 3.2 chain (USB "Gracenote" VBF → `OTAManager` arbiter → `Diag.exe` writer — [store & install chain](store-install-chain.md)) is *assumed* common to 3.0/3.1 — the unit is field-swappable 3.0→3.2 with a VIDA market-certificate reload afterwards [community: spaycetech via aoihu `RESEARCH.md`], and the store serves per-generation packages via separate repo channels (AA+ beta repo) [community]. **None of the W4 chain internals (QtArbiter, manifest keys, whitelist) has been verified on 3.0/3.1** — treat every wiki page as 3.2-scoped until a second dump lands (OQ31).

## Open questions (this page's backlog)

1. **Exact 3.0 SoC part number** — community reports Cortex-A9-class; needs a source (forum thread/parts photo/service doc) before we print a part.
2. **3.1 internals** — the only generation with zero public hardware data [community: AA+]; a single `platform_notes`-style run on a 3.1 would fix this.
3. Capture dumps for 3.0/3.1 (extends OQ31): the wiki's storage/boot/IPC/vehicle pages would gain a per-generation delta column; `ihu-emmc-dump` needs an A9 build.
4. Do the install-chain processes exist on 3.0/3.1 (`QtArbiter.exe` presence, `ManifestFile.ini` handling)? Cheap first check once any 3.0 filesystem capture exists.
5. DIM lane on 3.1; mic route per generation (analog vs digital) for voice-feature apps.

## Evidence log (dated, append-only)

- 2026-12-29 — page created (community request for a cross-generation developer sheet). Verified-this-pass: `r8a7790` strings in 3.2 (felic/Celan Ethernet drivers + hives); **zero** cross-generation tokens in the 3.2 bank (`IHU3.0`, `IhuGeneration`, `VDP1`, foreign R-Car parts — both encodings); `VDP1:` absence consistent with AA+'s 3.0-only decoder. All generation-history facts cited to: AA+ `docs/DETAILS.md`, ihu-emmc-dump README, aoihu `RESEARCH.md` (citing spaycetech forums), OpenIHU `carplay-fullscreen/README.md`, SensusProbe `platform_notes.md`.
- 2026-12-30 — **Phase B inference audit**: this page's [verified] footing re-checked by a raw-file rescan (548 files: full module bank + `boot/default/user` hives, ASCII + UTF-16LE) — `r8a7790` confirmed in `celan_felic_r8a7790.dll` + `veim.dll` + `default.hv`; `SPAIHU` build banners in 47 modules; foreign tokens `r8a7791/r8a7778/r8a7793`, `IhuGeneration`, `IHU3.0`, `IHU 3.0`, `VDP1` — zero hits. The `-mcpu=cortex_a9` ABI baseline additionally verified directly against the SensusDoom toolchain (line 80: `-target thumb-windows-msvc -mcpu=cortex_a9`). No claim on this page required downgrading; one typo fixed (coverage row `FBHD` → `FGHD`).
