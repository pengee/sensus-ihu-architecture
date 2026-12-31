# Media & Graphics

**Status: architecture traced (W6 pass 2026-12-29).** GPU identity proven from the shipped DDI; decode, display-composition and audio routing byte-verified; the residual runtime questions are listed at the end.
Evidence base: IHU 3.2 dump study — RAMIMAGE banks A/B + SWDL copies, ROM file section, `default.hv`/`user.hv`, and the local driver-registry table behind [driver registry](modules/driver-registry.md). Every string quoted below was byte-verified against its file the same day (ASCII + UTF-16LE counts in the [evidence log](#evidence-log-dated-append-only)). Companion pages: [NEventWatcher](modules/NEventWatcher.md) (the media-engine host), [GraphicsLib](modules/GraphicsLib.md), [PhysicalMemory](modules/PhysicalMemory.md), [DIMManager](modules/DIMManager.md), [AndroidAuto](modules/AndroidAuto.md), [APL import map](modules/apl-imports.md), [file index](modules/files-index.md).

## TL;DR

- **The GPU is a PowerVR Rogue (RGX) — there is no SGX anywhere in the build** (see [GPU identity](#gpu-identity-closes-oq15)): `DDI_RGX.dll` is IMG/Renesas Rogue DDK `1.2.WINEC7@2829345` (2016), carrying its own RGX microcontroller firmware; the whole bank contains **0** hits for `SGX` as a library and **0** for any GLES 1.x module. The surviving `SGX` strings are legacy naming inside the DTD display driver and GraphicsLib's old ES1.1 manager class [analysis: string census, counts in log].
- **Compositing is not Windows GDI — it is the OEM `DTD` kernel driver** (`DTD1:`), the display transfer engine with a 2D blitter (`DTD_2DG_REGISTER_*`). GPU output (`DDI_RGX.dll`), `GraphicsLib`, `DTDVideoRenderer` (video overlay) and `MON.dll` (camera) all open the same device [analysis: import + string evidence].
- **Video decode is hardware, via Renesas OpenMAX-R.** The DShow decoders register as `Renesas H264/MPEG-2/VC-1/DivX VideoDecoderFilter` and all five import `libomxr_core.dll`; the OMX component set (`libomxr_mc_h264d/m2vd/m4vd/vc1d/divxd`, plus an **H264 encoder** `libomxr_mc_h264e`) sits in the ROM file section on top of the **UVCS** codec-engine driver (registry `UVCSCMN`, prefix `VCP`) [analysis].
- **Audio is a wave multiplexer plus a control plane.** Playback rides `waveOut*` → `WAM1:` (built-in `WAPIMAN` = `waveapi.dll`) → six `wavedev*` endpoint drivers on R-Car SSI ports; source/volume/EQ/echo-cancel control rides `NSoundHandler`'s 22-command `NSOUND_FUNC_*` surface whose backend is the **sub-CPU** (`NSoundDeviceSubCpu`), with amp/DSP control at **Resona** (`TOM.exe`, [APL import map](modules/apl-imports.md)) and MOST as an alternate bus (`MLB1:`) [analysis].
- **Rear-view is a hardware fast path, not an app.** `MON.dll` (the monitor/RVC driver) flips the display input from CI/DI to the camera, activating the Renesas **FDPM** and **VSPM** engines on demand; `CamEvRecv.exe` is a small state machine (shift position, direction, speed threshold) that only requests the mode switch and shows/hides a GraphicsLib surface — closed far enough to retire most of OQ25 [analysis: see §Camera].
- **Homebrew**: EGL + GLES **2.0 and 3.0** (+ GLSL ES 3.00 runtime compile) are present and unauthenticated; windowed rendering goes through the OEM WSEGL layer; audio out is plain `waveOut`; the camera stream itself is **not** reachable from user space — only its mode events are [analysis: §Homebrew notes].

```mermaid
flowchart TB
    subgraph APPS["User mode"]
        QT["Qt/EBLib HMI<br/>(HMIManager, Navi_Main,<br/>UICommonLib, VehicleFunction)"]
        GL["GraphicsLib.dll<br/>UGM · canvas · capture"]
        GLIB["libegl → libIMGEGL<br/>libGLESv2 (284 exports)<br/>glslcompiler+USC"]
        ME["NEventWatcher.exe<br/>DShow graphs (quartz.dll)"]
        CAM["CamEvRecv.exe<br/>view-mode state machine"]
        WAVESDK["any app:<br/>waveOut*"]
    end
    subgraph IMG["GPU stack (IMG Rogue)"]
        DDIREG["DDI_RGX.dll<br/>display DDI + RGX FW<br/>DDK 1.2.2829345_20160413"]
        CLUM["client_um.dll<br/>PVRSRV* (144 exports)"]
        WSEGL["wsegl.dll / wsegl_usermem.dll"]
    end
    subgraph KERNEL["Kernel drivers (registry-proven)"]
        DTD["DTD.dll → DTD1:<br/>display transfer + 2DG engine"]
        MON["MON.dll → MON1:<br/>video-in · RVC · HDCP/LVDS auth"]
        LVS["LVS.dll → LVS1:<br/>LVDS ser/des + HDCP thread"]
        OMX["libomxr_* + uvcs_cmn.dll<br/>UVCS codec engine (VCP1:)"]
        VSP["VSPM (VSM) · FDPM (FDM) · S3ctl (S3C)"]
        MEM["PhysicalMemory.dll<br/>(unauthenticated RAM mapper)"]
        WAM["waveapi.dll → WAM1:<br/>wave mux"]
        WDEVS["wavedev CA1/HF/RG1/RG2/ho/usbaudio<br/>(SSI ports, TIMSEL routing)"]
        MLB["MLB.dll → MLB1: (MOST)"]
        SYS["SYS1: (OAL)<br/>SRAM · WDT · INAP375T status"]
    end
    PANEL["768×1024 panel (LVDS)"]
    AMP["Amp / DSP (Resona) · MOST ring"]
    CAMH["Rear camera (analog video-in)"]

    QT --> GL --> GLIB --> CLUM
    GL -->|LoadLibrary| MEM
    ME -->|H264/VC-1/MPEG/DivX filters| OMX
    ME --> WAM
    WAVESDK --> WAM --> WDEVS
    OMX --> VSP
    GLIB --> DDIREG
    ME -->|DTDVideoRenderer| MEM
    ME -->|DTDVideoRenderer| DTD
    DDIREG --> DTD
    DDIREG -.WSEGL swap.- WSEGL
    CAM -->|SetMonitorMode| MON
    MON -->|CI/DI→Camera| DTD
    MON -.activates on demand.- VSP
    CAMH --> MON
    MON --> LVS
    DTD --> PANEL
    MLB --> AMP
    SYS -.APIX2 status only.- PANEL
```

## GPU identity (closes OQ15)

The 3.2 build carries **exactly one** 3D driver, and it is Rogue-family [analysis: string census + import tables]:

| Component | Evidence | Reading |
|---|---|---|
| `DDI_RGX.dll` (541 KiB) | `RGX` ×199 ASCII, `SGX` ×0; version `1.2.WINEC7@2829345`; banner `(C) 2009-2016 Renesas Electronics Corporation. All rights reserved. 1.2.2829345_20160413`; embedded FW path `E:\dev\rogue\build\windowsce\generated\rgxfw\rgxfirmware_t0.elf`; BVNC compat-check strings (`RGXDevInitCompatCheck: Incompatible HW BVNC (%d.%s.%d.%d) and FW BVNC (%d.%s.%d.%d).`) | IMG **PowerVR Rogue** display+3D DDI, Windows CE 7 build, Renesas-licensed DDK (April 2016). The RGX firmware is linked inside the DDI |
| `libegl.dll` (9 KiB) → `libimgegl.dll` | 34 imports into `libIMGEGL.dll`, whose exports are `IMGegl*` | thin Khronos EGL façade over IMG's EGL implementation |
| `libGLESv2.dll` | **284** `gl*` exports; imports `client_um.dll`, `libIMGEGL.dll`, `USC.dll`, `glslcompiler.dll`; `PowerVR` ×1 | **OpenGL ES 3.0** — its own banners: `OpenGL ES 3.0 build 1.2.WINEC7@2829345`, `OpenGL ES GLSL ES 3.00 build …`; 37 ES3-only entry points among the exports (`glGenVertexArrays`, `glMapBufferRange`, `glTexStorage2D`, `glDrawArraysInstanced`, UBO + transform-feedback + sync families). ES 2.0 is a subset; **ES 1.x does not exist** (`GLESv1_CM`/ES1 module hit count 0) |
| `client_um.dll` | 144 exports `PVRSRV*`/`PVRPDP*` (`PVRSRVConnect` ✓), `RGX` ×38 | IMG services user-mode client (bridge into the DDI) |
| `wsegl.dll`, `wsegl_usermem.dll` | export `WSEGL_GetFunctionTablePointer` | CE window-system EGL layer used by the DDI for windowed swap |
| `glslcompiler.dll` + `usc.dll` | `RGX` ×33 | GLSL runtime shader compiler (USC = Unified Shader Compiler) |
| `ceddk.dll`, `ddi_nop.dll`, `dps.dll`/`k.dps.dll` | `k.dps.dll`/`hsehet.dll` reference the `DDI_RGX.dll` name string | CE-DDK bridge for the DDI, a null-DDI stub (present in RAMIMAGE2), and a debug/proxy consumer |

The R-Car H2 (R8A7790) SoC ships a **PowerVR Rogue GX6450**; this Renesas DDK build and the UVCS/VSP/FDP driver set around it are consistent with exactly that chip — the per-unit BVNC is only readable at runtime (`RGX` dumps behind debug flags) [analysis + community: OpenIHU hardware notes]. **OQ15 verdict for 3.2: Rogue (RGX), no SGX code path.** "SGX" survives only as a *name* in two places: the DTD kernel driver (`DTD_Init CeSetThreadPriority(SGX)`, `SGX: invalid plane number. %d` — UTF-16) and GraphicsLib's dormant ES1.1 manager (`NOGLES11Manager` class, `NGraphicsInitializer::NotifySGX`) — heritage from the Japanese-market predecessor platform, with no ES1 library to back it [analysis].

Also shipped next to the ROM file section: `FragmentShader*.bin`/`VertexShader*.bin` (navi + generic precompiled shaders — [file index](modules/files-index.md)), and two Renesas-IMG debug configs `REL_APIWrapper.ini` (`EGL_LIBRARY=libEGL_org.dll`, `GLES2_LIBRARY=libGLESv2_org.dll` — a library-redirection wrapper facility) and `REL_GPUMonitor.ini` (`KICK_MONITOR`/`INTERRUPT_MONITOR`/`MEMORY_MONITOR` switches, UTF-16, defaults `no`). No module in bank A references either ini name — the consumer is inside the IMG libraries' config loader or a separate REL tool [analysis; consumer open].

`default.hv` keeps the classic CE GDI display keys under `Drivers\Display` next to a **`DDI_RGX.dll`** subkey (`GLYPHCACHE\limit = 20480`, `SYSFNT` = Tahoma 400 weight) — the system font/glyph path of the same DDI [analysis: hive walk]. No `Drivers\BuiltIn\DISPLAY` row exists in the 106-entry built-in table: the display host is brought up early, outside `device.exe`'s built-in list (same picture as the cluster link, below).

## Display composition: `DTD1:`

`DTD.dll` is registered `BuiltIn\DTD` (`Prefix=DTD` → `DTD1:`) and its strings are register-level (`DTD_2DG_REGISTER_DTCR`, `…_ALPHR`, `…_STCR` …): a display transfer + 2D-blit engine driver. Everything that puts pixels on the panel touches it:

| `DTD1:` opener | Role |
|---|---|
| `DDI_RGX.dll` | GPU blit/flip into the display path (UTF-16 device string inside the DDI) |
| `GraphicsLib.dll` | OEM 2D: primary/overlay surfaces, `NGraphicDriver::Open Don't Open DTD Driver` |
| `DTDVideoRenderer.dll` | video plane (below) |
| `MON.dll` + `NEventWatcher.exe` (`NMonitorHandlerSPA`) | camera/video-in switching |

Panel resolution is confirmed by the HMI page manifest: every `.usc` screen is declared `768x1024+0+0` in `HMIManager.exe` (324 occurrences, UTF-16) — 768×1024 portrait. Backlight control exists at two levels: the NDeviceLib exports `NMonitorSystem::BacklightOn()/BacklightOff()` (i.e. through the monitor driver) and HMIManager's `HMIDisplayBackLightControlNtfTimer` class fed by the sub-CPU power-state event (`OnSubCpuCmdEvent_Interaction(On/Off:%02Xh … BackLight:%02Xh …)`) [analysis].

## GraphicsLib — the OEM graphics hub

Full export/import breakdown in the [GraphicsLib report](modules/GraphicsLib.md) (2,374 exports). The headline pattern — proven byte-exact this pass — is the **UGM** ("unified graphics memory") cross-process path: GraphicsLib `LoadLibrary`s **`PhysicalMemory.dll`** (`+OpenPhysicalMemoryDLL`, `Cannot Access PhysicalMemory.DLL.`) and maps owner-published physical buffers per owner name:

> `MapRegisterOnSharedMemory(HMIManager UGM) PhysicalAddress[%x] SourceSize[%x] pVirtualAddress[%x] (%d)` — plus the `(Navi UGM)` and `(Other)` variants and `+/- MapRegisterOnLocalMemory %X` (all UTF-16)

What W6 adds: UGM is not a fixed carve-out — GraphicsLib *allocates* it (`NUGM::Alloc` returns an `RGX_Memory` struct — the allocation goes through the Rogue DDI) and keeps budget accounting (`GL:UGM usage: Total=%dKB, 2D=%dKB, 3D=%dKB, dynamicSurface=%dkB, [%s] [%u]`). So a UGM buffer is a **live GPU-memory allocation whose physical address is published by its owner process** and mapped by others via the unauthenticated mapper ([PhysicalMemory](modules/PhysicalMemory.md)); there are no static physical constants in the hives (`UGM` count in `default.hv`: 0) [analysis]. Who publishes/consumes: HMIManager ("HMIManager UGM"), `Navi_Main.dll` ("Navi UGM"), and `DIMManager.exe` renders cluster zones on `GraphicsLib` offscreen surfaces ([DIMManager](modules/DIMManager.md#internals-analysis-imports-strings)); the same library also implements the sanctioned screen capture (community `ce-screenshot` tool, original author `sls13n`: <https://github.com/sls13n/sensus-ihu>).

## Video pipeline

### DShow filter estate (registry census)

`default.hv` carries the full DirectShow COM registration (`CLSID → InprocServer32 → DLL` + friendly name + pin/`ConnectsToPin` wiring). Hardware video decoders are explicitly branded (UTF-16, ×3 each): **`Renesas H264 VideoDecoderFilter`** (`DecoderFilterH264.dll`), **`Renesas MPEG-2 VideoDecoderFilter`** (`DecoderFilterMp2v.dll`), **`Renesas VC-1 VideoDecoderFilter`** (`DecoderFilterVc1.dll`), **`Renesas DivX VideoDecoderFilter`** (`DivXVideoDecoder.dll`); `DecoderFilterMp4v.dll` completes the MPEG-4 leg. All five import `libomxr_core.dll` (5 funcs) — decode happens on the codec engine, not on the ARM [analysis: imports].

Audio decoders are **software** filters: MP3 (`mp3decfilter`), WMA (`wmadecfilter` + `wma9declib`/`wmaProdeclib`), AAC (raw/ADTS/ADIF + `heaacv2dec`), FLAC (`flacdecfilter`/`flacdec`), AC-3 (`ac3decfilter`), **SBC** (`sbcdecfilter` = "SBC Decode Filter", the BT-audio leg) — plus parsers (ID3-era `mp3parser`, `aacparser`, `flacparser`, `wmaparser`, `waveparser` incl. the OEM **`Melco Wave Parser`**) and splitters (`ASFAVSplitter`, `AVIAVSplitter`, `MKVAVSplitter`, `MP4AVSplitter`/`MP4Splitter`, `MPGAVSplitter`, `DivXAVSplitter` + the **`DivX AV Splitter PULL`** variant — a pull-mode variant so the engine can drive demuxing itself). Subtitle filters: `SubRip`/`SubViewer`/`MicroDVD`/SSA parsers + `DivXSubtitleDecoder`. Sinks: **`DTD Video Renderer`** (below), `DivXVideoRenderer.dll` (a GDI-only fallback sink — no EGL/DTD imports), `downmixerfilter.dll`, and the standard Audio Renderer CLSID re-registered by the OEM. Source side: `AAP H264 Source`, `Symbio H264 Source`, `DLNA SOURCE Filter`, `Local File Streaming Source Filter`, `BT Source Filter` (`BTSourceFilter.dll`) [analysis: hive map reconstructed from `default.hv`].

**Phone-projection source filters (W5):** the two projection stacks arrive as a pair of DShow sources registered under `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\` and disambiguated by hive GUIDs — `{C3521B89-…}` → `DefaultAAP H264 Source` = **`AAPSourceFilter.dll`** (Android Auto) vs `{C524D951-…}` → `DefaultSymbio H264 Source` (CarPlay) — each fed by a named shared-memory H.264 ring written by the producing app (AndroidAuto adapter / DiPO), consumed by the media engine in `NEventWatcher.exe`. Full chain: [AndroidAuto report](modules/AndroidAuto.md#video-audio-to-ihu-surfaces) [analysis]. *(W6 re-verification: both GUID records and both DLL values byte-present in `default.hv`; the Symbio side's InprocServer32 is `DipoSourceFilter.dll` — Symbio being the CarPlay delivery stack.)*

### Hardware decode chain (OpenMAX-R on UVCS)

The OMX-R stack spans modules + ROM file section: `libomxr_core.dll` (standard `OMX_GetHandle`/`OMX_SetupTunnel` core) + components `libomxr_mc_{h264d,h264e,m2vd,m4vd,vc1d,divxd,vcmn,vdcmn,cmn}.dll` + `libomxr_utility.dll` (imports `MmngrIF.dll` — buffers via the IPMMU `MEM0:` manager, as W2 noted) + `libomxr_cnvosdep/cnvpfdp/videoconverter` (colour convert/scaling via `FdpmIF.dll`/`S3ctlIF.dll`). The engine underneath is registered too: **`UVCSCMN`** ("UVCS Driver", `uvcs_cmn.dll`, `Prefix=VCP`, six `RegBase` windows `0xFE900000`/`0xFE900200`/`0xFE908000`/`0xFE910000`/`0xFE910200`/`0xFE918000` — the R-Car H2 codec/VSP register block), plus **`VSPM`** (VSP Manager, `Prefix=VSM`), **`FDPM`** (Fade/Dither Processor, `Prefix=FDM`) and **`S3ctlDrv`** (`Prefix=S3C`, `RegBase=0xE6784000`) [analysis: registry table]. Note the presence of the **H.264 *encoder*** component (`libomxr_mc_h264e`) with no identified consumer in either bank — nothing records to H.264 in the HMI today (open).

### DTDVideoRenderer — the video plane

`DTDVideoRenderer.dll` is an overlay-mixer sink (`CLSID_OverlayMixer`, `CLSID_OverlayMixer2`, `MEDIASUBTYPE_Overlay`, AYUV/IYUV subtypes): it opens **`DTD1:`**, brings up the VSP scaler (`VspmIF.dll` import; `[ERROR  ] %s VSP Manager open error`), and `LoadLibrary`s `PhysicalMemory.dll` for the frame buffers (`Already PhysicalMemoryDLL Opened.`, `+ MapRegisterOnLocalMemory %X`) — decoder output frames are handed over as physical addresses and displayed as a hardware plane, bypassing the compositor ([PhysicalMemory consumers table](modules/PhysicalMemory.md#consumers-analysis-string-import-evidence)) [analysis].

### Cluster display link (APIX2) — added 2026-12-29 {#cluster-display-link-apix2-added-2026-12-29}

The driver display (DIM) is **not** driven by its own SoC graphics from the vehicle side: the IHU composes cluster content zones and streams them over an **APIX2 serial display link** through an **INAP375T** serializer/deserializer — kernel status via `IOControl(SYS_GET_INAP375T_STAT)` (`NEventWatcher` diag surface), app-side link parameters in APS (`APIXTimeoutIHU`, `APIXRetryIHU`, keepalive timer/frequency, `EnableAPIX2Log`). Zone composition = `DIMManager.exe` (GLES + offscreen surfaces through `GraphicsLib`) — see [DIMManager report](modules/DIMManager.md). No display/APIX driver appears in the `Drivers` registry, so serializer setup lives in OAL/early boot (open). Base gauge rendering (speed/RPM/fuel) is DIM-ECU-local — the IHU only fills content zones [analysis: DIMManager has zero gauge strings/subscriptions].

W6 addendum: do **not** confuse this with the `LVS1:` driver — `LVS.dll` (`BuiltIn\LVS`, `Prefix=LVS`) is the LVDS **serializer/deserializer manager for the video-in/monitor link** (`MakeFrameForSerializer`/`MakeFrameForDeserializer`, `SerDevID` reads, an HDCP auth thread `LvsFuncHDCPThread`, UART-controlled deserializer), and `MON.dll` drives its auth state machine (`MonAUTH_LVDS_StartDSAuth`, `MonAUTH_LVDS_ReqDSKSVList`, `MonAUTH_LVDS_SetDSEncrypt`) — HDCP on the external video input, not the cluster lane [analysis].

## Audio

### Wave path (what actually plays sound)

```
waveOut*/waveIn* (coredll) → waveapic.dll / k.waveapic.dll  (client, opens WAM1:)
    → waveapi.dll  = BuiltIn\WAPIMAN "wave mux" stream driver (Prefix=WAM, WAM1:)
        → wavedev* endpoint drivers (Prefix=WAV; registry indices):
           WaveDevHF   Index=1   hands-free (Mic/Line-In volume+mute)
           WaveDev_ho  Index=3   main out — owns amp select (WAVEOUT_AMP_SELECT [%d])
           WaveDevCA1  Index=5   CD digital audio (WAVEOUT_CDDA_START/STOP) + SSI route
           WaveDevRG1  Index=6 / WaveDevRG2 Index=7  (SetSoundRoute *pSRCOUT_TIMSEL2/3)
           wavedev_usbaudio (USB ExtAudio_Class, Prefix=WAV)
```

All endpoint drivers program R-Car SSI ports directly (`startDma: pSSI->SSICR0 = 0x%08X`, `SetSoundRoute: *pSRCOUT_TIMSEL0 = 0x%08X`), and the mux is a first-class scheduler (`WAPIMAN` sets `Priority256=130`, `NotificationThreadPriority=251` — above the endpoint drivers at 96) [analysis: registry + strings]. This mux is the reason several sources (navi prompt, media, phone) can play at once — and the reason a naive homebrew `waveOutOpen` competes by priority rather than by exclusivity.

### Control plane: `NSoundHandler` and the sub-CPU

Inside [NEventWatcher](modules/NEventWatcher.md), the sound handler exposes a **22-command `NSOUND_FUNC_*` control surface** (36 log strings) that fans into: voice-recognition mode (`SET/GET_VR_MODE`, `START/STOP_SERVER_VR`, `SET_VOICE_INPUT_TARGET`, `GET_ASR_DATA[_SIZE]`), telephony acoustics (`SET_HFT_VOLUME`, `SET_EC_DATA`, `SELECT_EC_REF_CHANNEL`, `GET_ECNC_LIB_VERSION` — echo cancel/noise control), input plumbing (`SET_DIGITAL_MIC_INPUT_CH`, `SET_COMP_AUDIO_HIGH_FREQ_PARAM`, `START/STOP_EXTERNAL_AUDIO_INPUT`), the **ICC** codec-control set (`SET_ICC_INITIALIZE / SET_ICC_OPERATION / SET|GET_ICC_DEBUG_DATA`), play/encode (`PLAY_SOUND`, `ENCODE_SOUND` — the Melco DCWP thread) and `GET_WAVE_DEVICE_ID`. Its device backends are `NSoundDeviceSubCpu` (control to the sub-CPU — the real audio router) and `NSoundDeviceWaveIn/WaveOut` (`NSoundOutputTestToneThread::OpenWaveDev() waveOutOpen`) [analysis].

The device tokens from the NEventWatcher page **are real** (UTF-16-only; an earlier ASCII-only grep missed them) and sit next to their logical labels in an in-image table [analysis, counts in log]:

| Device | Adjacent label(s) | Reading |
|---|---|---|
| `SPU1:` | `Compress Audio Output` (inside the `NAudioPlayerDeviceDShow` string block) | the media engine's compressed-audio output device (player → router). The `SPUWorkOutputOffset`/`SPUWorkBufferSize` config values in `default.hv` (next to `DSFilter8`, `AC3Decoder8`) tune these player buffers — `SPU` otherwise remains an OEM-era name [inferred] |
| `ICC1:` | `CLS_SND.LOG` | the codec/amp control device behind the `NSOUND_FUNC_*ICC*` commands (inter-IC control plane; functional detail open) |
| `WID1:` | `Voice Input` (+ `BD DVD Input`, `BT Input`, mic-setup keys) | wave **in** endpoint #1 — ASR/HFP capture |
| `WID2:` | `RG Output`… (in the out-label block) | wave in/out pair with the RG endpoint driver |
| `WOD1:` | `RG Output`, `Internet Radio Output`, `Compress Audio Output2/3/4`, `BT Output`, `Voice Output` | wave **out** endpoint with the logical-bus labels |
| `SRD1:` | `SRD_RecvEvent`, `SRD_TemperatureEvent`, `SRD_Gyro_TemperatureEvent`, `SRD_STORE_DATA` | **not audio at all** — the `NSensorHandler` sensor-data device (accel/gyro + temperatures) |

### Buses and brains: MOST, Resona, Gracenote, Bluetooth

- **MOST**: `BuiltIn\MLB` (`MLB.dll` → `MLB1:`, opened by `NMostHandler`, "MLB not found" log) with companion `MLB_MEP.dll` = **`MELCO MOST ETHER PORT`** — Melco's MOST bridge [analysis]. Routing/arbitration context: AMM IPI events (kept from the earlier stub) — source change/TACancel/start-end notify [analysis].
- **Amp/DSP (Resona)**: volume/path control to the Continental **Resona** amp rides `RN_OutputManager_*` / `RNCommMgr::DoResonaFunc(ResonaCmdEvent)` (HMIManager + `TOM.exe`, 5× `Resona`, 8× `IPI_TOM` strings); the full TOM verdict lives in the [APL import map](modules/apl-imports.md) [analysis].
- **Gracenote**: tagging/recognition runs from the APL side (`gnsdk_*.dll` ×6, `Player.exe`) — see [APL import map](modules/apl-imports.md); the ROM side only carries the settings toggles (`Get/SetGracenoteDatabaseLookupStatus`, `GracenoteDBUpdateNDB` in HMIManager/AppSettingLib) [analysis].
- **BT audio**: A2DP/SBC comes in through `NEventWatcher` (`BTA4:` + `sbcdecfilter` + `BT Source Filter`) into the same graph → mux; protocol side in [NEventWatcher](modules/NEventWatcher.md) [analysis].
- **CSR silicon patches** (kept from the earlier stub, re-verified present in the ROM file section): `FW_PATCH_CSR8311A08.psr`, `FW_PATCH_CSR8311A12.psr`, `DSP_PATCH_CSR8311A08.pat` — the Bluetooth controller is CSR8311 [analysis: file section].
- Watchdog interaction: certain AV paths reset 3.2 units [field: SensusProbe].

## Camera & rear view (closes most of OQ25)

The rear-view chain has three actors, and **video never enters user space** — only mode commands do [analysis]:

1. **`MON.dll`** (`BuiltIn\MON` → `MON1:`) is the monitor/RVC (rear-view camera) driver. Its RVC log class owns the switch: `[DISP] CI/DI -> Camera` / `[DISP] Camera -> DI`, `monDispCameraFromCIDIScreen`, `monDispDIScreenFromCamera`, `MonGetCameraInputStatus`, `SetMonModeCameraForColdStart` (camera can come up **before** the UI — cold-start mode), and it lazily activates the two R-Car engines the camera path needs: `Activate FDPM driver!!` + `Activate VSPM driver!!` (`ActivateDeviceEx` on `Drivers\FDPM`/`Drivers\VSPM`). Talk back to the safety side goes over SCIF: `monSetPonCamAutoJdgStopReq(): mon_SCIFCmdWrite MON_SCMD_PON_CAM_JDG_STOP_REQ`. It opens `DTD1:` for the display switch and `LVS1:` for the ser/des link [analysis: MON.dll strings + registry].
2. **`CamEvRecv.exe`** (58 KiB, M-CPU build `C:\SPAIHU\M-CPU\…\CamEvRecv.pdb`) is a small bus subscriber, not a player: it allocates a shared-memory command block **`CAMRev_Cmd_Mem`** (also read by `HMIManager.exe` — `UIHMIService::OnChartEventDispatchFin [CamEvRecv][CAMRev_Cmd_Mem] …`, which is how the nav chart gets hidden), receives `Cam_CtrlChg_Event`/sub-CPU view-mode notifications (`[CPUCMD_ID_NOTIFY_VIEWMODE] Rear` / `NoImage`) and runs a documented-by-strings state machine (`CamEvRecv_Factory::getActor_`: `ShiftPosition`, `VehicleDirection`, `HardwareKey`, `CameraSystemStatus`, `StartupParam`) with the legal-speed gate `Enter Backing Event [GetParkingDeactivationSpeedUS = %d(m/H)]` — i.e. **reverse gear + direction + speed threshold**, sourced from the sub-CPU lane (`NSubCpuSystem::SendCmd`, callback import). Its outputs: `SetMonitorMode(%d -> %d)` (→ `NMonitorSystem`/`MON1:`), `IPI_VF::RequestCameraViewChangeToVFunc()` toward the vehicle-function domain, and pure-cosmetic surface ops via GraphicsLib: `m_Surface_CAMERA.Show(x=%d, y=%d, w=%d, h=%d)` + `m_Surface_HMI.Flip` / `m_Surface_DOCVIEW(cover).Flip`. Log: `CAMEV.LOG` [analysis].

Build-scope caveat (2026-12-31): **later 3.2 builds export an app-addressable camera trigger.** The community JP bench's 2021-09-08 image adds exactly one IPILib family, `IPI_CamEvRecv` (8 classes incl. an `ExtIF` message parser; sender `NotifyCameraActivationEvent(int)`), and the same image's `HMIManager.exe`/`CamEvRecv.exe` gain `PAC360KR` classes and `Enter Backing Event Korea` strings - Korean-market support [community bench: daifuku-labs, issue #3]. Our 2020 dump carries none of these (verified zero; `HMIManager.exe` holds only `PAC360`/`PAC360_JP`), so the 'no app path' verdict above is **build-scoped**: on later images a camera-activation IPI surface exists for apps → [IHU Generations §3.2 cross-build drift](ihu-generations.md#32-cross-build-drift-2026-12-31-community-bench-cross-check).
3. **`NEventWatcher.exe`** (`NMonitorHandlerSPA`) brokers monitor state to the bus: opens `MON1:`/`LVS1:`/`DTD1:`/`CMU1:`, republishes `NMonitorCammueStatusEvent`, `CMU_DIST_PARAM_REAR_CAMERA_EVENT`, HDCP auth state (`CMU` = the camera/monitor unit: gamma + distortion-adjust commands `CMU_BEP_GAMMA_BACKUP_SET`, `NMON_CMU_SUBCPU_CMD_GET_CAMMUE_STATUS`, `…_GET_PICTURE_ADJUSTMENT`) — **`CMU1:` has no built-in registry row and no producing module in the bank**: an OAL-side device (open; runtime `CreateFile` trace decides) [analysis].

Runtime leftovers: actual gear-signal latency and the SH-side command numbering for `CPUCMD_ID_NOTIFY_VIEWMODE` (SH firmware territory, cf. [hardware & storage](hardware-storage.md)).

## Homebrew notes

- **GPU**: EGL (`libegl.dll`) + GLES 2.0/3.0 (`libGLESv2.dll`, ES 3.0 by its own banner — VAOs, instancing, UBOs, transform feedback all exported) + the DDI chain are all importable by any process; runtime GLSL ES 3.00 compile works (USC/glslcompiler). **GLES 1.x is not available** — an ES1-era port must be retargeted to ES2+ (or CPU-rendered); the proven community port sidesteps the question entirely [community: SensusDoom by aaayd, <https://github.com/aaayd/SensusDoom>]. Windowed swap goes through `wsegl.dll`; windowing/topmost conventions: [App platform](app-platform.md).
- **Screen capture** is a supported GraphicsLib call (`NGraphicFrame::Capture`, `NProcWindowCanvas::Capture*`) — implemented as `ce-screenshot` (original: `sls13n/sensus-ihu`) [community].
- **Video**: the overlay plane is claimable by any process that can build a DShow graph (`quartz.dll` present) around `DTDVideoRenderer` — but the plane is physically mapped and single-owner at runtime: two graphs owning it will collide *(runtime)*. The cheap portable path is an EGL texture fed by `eglCreateImageKHR`/`glEGLImageTargetTexture2DOES` (the pattern EBLib itself uses) rather than the overlay [analysis: EBLib imports].
- **Audio out**: plain `waveOut*` → `WAM1:` — the path emulator/homebrew audio rides (priority-scheduled by the mux, not exclusive) [analysis; community: OpenIHU (orig. x119) docs].
- **Camera**: no pixel access from user space — hardware path only; subscribe to the monitor/camera events on the bus instead ([NEventWatcher homebrew notes](modules/NEventWatcher.md#homebrew-notes)).
- **Shared graphics memory**: UGM allocations can be *mapped* by anyone via PhysicalMemory (no ACLs, [PhysicalMemory](modules/PhysicalMemory.md)); *allocation* is normal RGX heap through GraphicsLib. Mapping someone else's live UGM by guessed physical address = the same fragile territory as the RPM claim ([Vehicle Data Plane](vehicle-data.md#rpm-claim)).

## Open questions

1. Exact GPU chip ID (GX6450 assumed from R-Car H2): read live BVNC via the DDI's debug facility *(runtime)*.
2. `REL_APIWrapper.ini`/`REL_GPUMonitor.ini` consumer (IMG config loader vs. external REL tool) — no in-bank reference found.
3. `libomxr_mc_h264e` (H.264 **encoder**): who uses it? No importer in either bank.
4. Which process owns the `DTD1:` overlay plane for AA/CarPlay playback in practice (media engine via `DTDVideoRenderer` is the strong candidate — confirm with a plane-ownership trace) *(runtime)*.
5. `CMU1:` provider (OAL?); `SPU1:`/`ICC1:` functional owner beyond the label table; `SRD1:`/`NSNSR_*` sensor naming *(runtime CreateFile trace)*.
6. APIX2 frame format & FullAppScreen video transport (unchanged — [open-questions #33](open-questions.md)).
7. OAL-side serializer setup for INAP375T (no `Drivers` registry entry exists).

## Evidence log (dated, append-only)

- 2026-12-29 — **maintainer correction at integration:** the first draft called `libGLESv2.dll` "**ES 2.0 only**" — inferred from ES1-absence, and **wrong**. Recheck against the binary: its own banner strings `OpenGL ES 3.0 build 1.2.WINEC7@2829345` (A=1) and `OpenGL ES GLSL ES 3.00 build …` (A=1), plus **37 ES3-specific entry points** among the 284 exports (`glGenVertexArrays`/`glBindVertexArray`, `glMapBufferRange`, `glTexStorage2D`, `glDrawArraysInstanced`, `glBeginTransformFeedback`, `glFenceSync`, UBO family). The field note ("Rogue-class GPU with GLES 3.0", SensusProbe `platform_notes.md`) is vindicated; only **ES 1.x** remains genuinely absent.
- 2026-12-29 — **W6 pass** (byte-verification, counts as ASCII/UTF-16LE of raw file bytes): `DDI_RGX.dll`: `RGX` 200 raw/199 ASCII/29 UTF-16, `SGX` **0**, `DTD1:` U=1, `1.2.WINEC7@2829345` A=3, Renesas 2016 banner A=1, rogue FW path A=1, BVNC check A=1. Bank-wide: any `GLESv1`/ES1 module **0** (grepmods); `SGX` strings only in `DTD.dll` (U, incl. `DTD_Init CeSetThreadPriority(SGX)`, `SGX: invalid plane number. %d`) and `GraphicsLib.dll` (`NOGLES11Manager` A=12, `?NotifySGX@NGraphicsInitializer@@IAAXXZ` A=1). All four banks (RAMIMAGE/2, SWDL/2) carry `DDI_RGX.dll`; module-name scan of all four finds no `ddi_sgx`/`sgx`/`glesv1`/`es1` module (0 each). `libGLESv2.dll` gl\* exports **284**; `client_um.dll` exports **144**. `GraphicsLib.dll`: UGM map strings (HMIManager/Navi/Other variants) U=1 each, `PhysicalMemory.dll` U=1, `GL:UGM usage…` U=1, `NGraphicDriver::Open Don't Open DTD Driver` A=1, `DTD1:` U=1, export `?Alloc@NUGM@@QAA?AURGX_Memory@@KH@Z` (byte-exact, mixed case); importers (bank sweep): HMIManager, Navi_Main, NEventWatcher, CamEvRecv, EBLib, UICommonLib, FontLib, k.waveapic. `default.hv`: DDI_RGX key region A=0/**U=1** with `GLYPHCACHE`/`SYSFNT`; `UGM` **0**; `768x1024+0+0` in HMIManager U=**324**; `NSOUND_FUNC_` raw **36** (22 distinct commands) in NEventWatcher; device tokens `SPU1:` U=2, `ICC1:` U=1, `WID1:` U=1, `WID2:` U=1, `WOD1:` U=1, `SRD1:` U=1 (context: `Compress Audio Output`/`CLS_SND.LOG`/`Voice Input`/out-label block/`SRD_Gyro_TemperatureEvent`) — corrects this wave's interim ASCII-only false negative (own tooling bug: joined-string count before UTF-16, caught before publication). MON.dll: RVC/FDPM/VSPM/SCIF strings U=1 each, `DTD1:` U=2, `LVS1:` U=1. CamEvRecv: `CAMRev_Cmd_Mem` U=8, `Cam_CtrlChg_Event` U=2, `CAMEV.LOG` U=1, `SetMonitorMode`/`CPUCMD_ID_NOTIFY_VIEWMODE` Rear/NoImage/`GetParkingDeactivationSpeedUS` U=1 each. `default.hv` DShow census reconstructed: `Renesas H264/MPEG-2/VC-1/DivX VideoDecoderFilter` U=3 each, `AAP H264 Source`/`Symbio H264 Source` U=2 each (`AAPSourceFilter.dll`/`DipoSourceFilter.dll` U=1 each), `DTD Video Renderer` U=2, `Melco Wave Parser` U=2, `SPUWorkOutputOffset` U=2. Decoder filters all import `libomxr_core.dll` A=1. `wavedev_ho` `WAVEOUT_AMP_SELECT [%d]` U=1; `wavedevCA1` `WAVEOUT_CDDA_START` U=2 + `*pSRCOUT_TIMSEL0` U=1; `wavedevRG1` `*pSRCOUT_TIMSEL2` U=1; `waveapic.dll` `WAM1:` U=1. Registry rows: `BuiltIn\DTD`, `BuiltIn\MON`, `BuiltIn\LVS`, `BuiltIn\MLB`, `BuiltIn\WAPIMAN` (WAM, prio 130), WaveDev indices 1/3/5/6/7 (WAV), `UVCSCMN` (VCP, RegBases 0xFE900000…0xFE918000), `VSPM` (VSM), `FDPM` (FDM), `S3ctlDrv` (S3C, RegBase 0xE6784000). TOM.exe (sha `613dc17a0d22`): `IPI_TOM` A=8, `Resona` A=5. `MLB_MEP.dll`: `MELCO MOST ETHER PORT` A=1. CSR patch files present in ROM file section (3/3). REL inis decoded UTF-16.
