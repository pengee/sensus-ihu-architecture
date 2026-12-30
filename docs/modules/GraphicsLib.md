# Module report: `GraphicsLib.dll` (OEM 2D/3D graphics hub)

**Status:** analyzed (pefile census + string verification 2026-12-29; no disassembly needed for the scope claimed here)
**Buckets:** graphics / ipc — the hub every OEM UI process draws through. **Present in:** RAMIMAGE ☑ (also RAMIMAGE2/SWDL — same-name copies)
**Evidence base:** IHU 3.2, RAMIMAGE bank A · 1,112,576 B · import/export tables + ASCII/UTF-16LE string sweep, all quotes byte-verified with counts in the [evidence log](#evidence-log-dated-append-only). Cross-module importer sweep over the 407-module bank.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/GraphicsLib.md).

## Role

GraphicsLib is **not** a thin wrapper — it *is* the OEM graphics stack between apps and the Rogue display DDI: a 2,374-export C++ class library providing a canvas/surface model, image codecs, font drawing (delegating to FontLib), GL context management, the cross-process **UGM** shared-graphics-memory layer, DTD driver access, and the platform's sanctioned screen-capture primitives [analysis: export census]. HMI apps (HMIManager, `Navi_Main.dll`, UICommonLib) and the device host ([NEventWatcher](NEventWatcher.md), 37 imports for text draw) link it directly; even the rear-view receiver [CamEvRecv](../media-graphics.md#camera-rear-view-closes-most-of-oq25) (86 imports) uses it to show/hide the camera surface [analysis: bank-wide importer sweep].

## Interface (exports, by class family)

Top families of the 2,374 exports (prefix census) [analysis: demangled-name histogram]:

| Family | N | What it is |
|---|---:|---|
| `NCanvas` (+`NCanvasBase`, `NTransformCanvas`, `NAlphaCanvas`, `NAlphaBlendCanvas`) | 178+ | 2D drawing core: blits, alpha blend, symbol sub-draws (`DrawSymbolSubUGM`, `GetDrawData[BITBLTA,32bpp]`-style error strings) |
| `NGLESObject` | 150 | GL object wrapper (textures via `glTexImage2D` etc.) |
| `NGraphicDevice`, `NGraphicSystem`, `NGraphicDriver`, `NGraphicsInitializer` | ~130 | device lifecycle, UGM block/canvas-head management (`GetUGMBlock`, `InitializeUGMBlocks`, `GetUGMCanvasHead` + usage logging) |
| image codecs | 152 | `NJpeg` 70, `NGif` 50, `NPng` 32 (+`NBmpFileUtil`) — self-contained bitmap I/O |
| `NFontDraw` | 46 | text draw engine (FontLib-backed, incl. Arabic path used by NEventWatcher) |
| **UGM** | 65 | `NUGM` 39 (`Alloc`/`Free`/`GetBlock`/`GetCanvas`), `NUGMBlockList`, `NUGMBlock`, `NUGMAccess` (`GetAddress`), `NUGMCanvasHead` |
| surfaces | ~70 | `NSurface`, `NOffscreenSurface` (exported constants incl. `Create/Destroy/GetFB/SynchronizeStart|End`), `NPrimarySurface` (`Flip`, `WaitForFlipDone`, `GetPriSurfNo`, `SetDisplayOffset`), `NEGLPixmap`, `NVideoSurface`, `NSurfaceFlipManager`, `NPixmapManager` |
| window canvases | ~60 | `NWindowCanvas`, **`NProcWindowCanvas`** (named cross-process canvas: `GetCanvasName`, `proc_canvas_name_num`), `NAlphaProcWindowCanvas`, `NAlphaWindowCanvas` |
| capture | — | `CaptureSurface` on canvases/offscreen, `CaptureVideoSurface`/`CapturePrimarySurface`/`CaptureGdiSurface`/`MakeUgmCommandForCapture` on `NProcWindowCanvas`, `NGraphicFrame::Capture` |
| 3D helpers | ~60 | `N3DDevice`, `N3DXModel(Light/Ex)`, and DX-style math exports (`N3DXMATRIX`, `N3DXVECTOR2/3/4`, `N3DXQUATERNION`, `N3DXCOLOR`, `N3DXPLANE`) — CPU-side transform for GLES renderers |
| legacy ES1 | 9 | `NOGLES11Manager` (Init/MakeCurrent/UnBindContext, `g_InitializeCount`), plus `NGraphicsInitializer::NotifySGX` — dormant 1.1-era code paths, **no GLES 1.x library exists in the build** [analysis] |
| map/navi helpers | ~100 | `NMapSymbol`/`NUserSymbol`/`NSymbol` + cache obj-lists (Navi-specific overlays), `NNaviWindow` |

Imports (8 DLLs): `libGLESv2.dll` 77, `NStandardLib.dll` 96, `FontLib.dll` 76, `COREDLL.dll` 75, `libegl.dll` 10, `NSystemInfoLib.dll` 4, `NStorageLib.dll` 7, `ole32.dll` 3. **`PhysicalMemory.dll` is deliberately *not* a static import** — it is loaded on demand (`+OpenPhysicalMemoryDLL`, `Already PhysicalMemoryDLL Opened.`, `Cannot Access PhysicalMemory.DLL.` — UTF-16) [analysis: import table + strings].

## The UGM pattern (shared graphics memory)

**UGM = the shared GPU-memory pool**: allocations come from the Rogue DDI heap — `NUGM::Alloc` literally returns `RGX_Memory` (export `?Alloc@NUGM@@QAA?AURGX_Memory@@KH@Z`) — and are budget-accounted (`GL:UGM usage: Total=%dKB, 2D=%dKB, 3D=%dKB, dynamicSurface=%dkB, [%s] [%u]`; also head/block-usage lines, `GL:` log family ×55, UTF-16) [analysis]. Cross-process sharing works by *physical address*:

> `MapRegisterOnSharedMemory(HMIManager UGM) PhysicalAddress[%x] SourceSize[%x] pVirtualAddress[%x] (%d)` — and the `(Navi UGM)` / `(Other)` variants; `+/- MapRegisterOnLocalMemory %X` for in-process ranges (UTF-16, U=1 each)

The mapper behind these is [PhysicalMemory.dll](PhysicalMemory.md) (ioctl 3-class mapping, **no ACLs**) — GraphicsLib is the reference consumer documented there. Consequences [inferred from exported API + strings]: an owner (HMIManager, Navi) allocates, exports physical addresses over its own channel, and peers map read/write; a third-party process with the same library can allocate its own UGM, and — since the mapper validates nothing — can *map any address it learns about*. Which channel publishes the addresses (NSystemInfoLib info-table? FDB payload?) was not recovered statically (open) [analysis].

## Consumers (who imports GraphicsLib, bank sweep)

| Consumer | Notes |
|---|---|
| `HMIManager.exe` | the "HMIManager UGM" owner; full canvas stack |
| `Navi_Main.dll` | "Navi UGM" owner; map symbol overlays |
| [DIMManager](DIMManager.md) | cluster zones on **`NOffscreenSurface`** render targets → APIX2 link ([media-graphics §cluster](../media-graphics.md#cluster-display-link-apix2-added-2026-12-29)) |
| [NEventWatcher](NEventWatcher.md) | 37 imports — text measurement/draw (Arabic shaping) with no in-image caller log; candidate monitor-OSD/phonebook render *(open, tracked there)* |
| `CamEvRecv.exe` | 86 imports — camera cover/`Surface_CAMERA.Show(...)` + `Flip` on view-mode change ([media-graphics §camera](../media-graphics.md#camera-rear-view-closes-most-of-oq25)) |
| `EBLib.dll`, `UICommonLib.dll`, `FontLib.dll`, `k.waveapic.dll`* | EBLib is the SCOOT-based UI toolkit (`EBScoot` source paths) used by Qt-era HMI components; *the k.waveapic hit is a name-string occurrence, treat as weak |

## Notable internals

- **Bottom edge:** `NGraphicDriver::Open Don't Open DTD Driver` — the software blit path binds the OEM display driver **DTD1:** (UTF-16 string present); GPU path goes `libegl → libIMGEGL → client_um → DDI_RGX` ([media-graphics §GPU](../media-graphics.md#gpu-identity-closes-oq15)). Primary-surface APIs (`GetPriSurfNo`, `WaitForFlipDone`, `SetDisplayOffset`) are plane management on that engine, not GDI.
- **Capture is first-class:** the frame-readback path used by the community `ce-screenshot` tool (original author `sls13n`: <https://github.com/sls13n/sensus-ihu>) is exported API (`NGraphicFrame::Capture`, `NProcWindowCanvas::CaptureVideoSurface`/`CapturePrimarySurface`) — a 768×1024 BMP does not need PhysicalMemory at all [community + analysis].
- **Precompiled shaders** for the GL path ship as ROM files (`FragmentShader*.bin`, `VertexShader*.bin` — [file index](files-index.md)); the Navi variant pairs with `Navi_Main.dll`.
- **Legacy taxonomy:** classes still speak `SGX`/GLES-1.1 (`NotifySGX`, `NOGLES11Manager`) while every real GPU call goes to the **Rogue** DDI — a naming fossil of the Japanese-market predecessor, useful as a platform-lineage marker, misleading as a hardware claim [analysis].

## Open questions

1. Which channel carries UGM physical-address handoff between owner and peer processes (inspect `NUGMAccess::Open` callers at runtime; candidates: NSystemInfoLib handler table, FDB events).
2. UGM total-size ceiling (the `%d KB / %d KB (Max UGM usage %d KB)` line has its constants in code — readable at runtime or in a targeted decompile).
3. NEventWatcher's actual call sites for text draw (tracked in its report).
4. Whether `NEGLPixmap`/`NVideoSurface` wrap EGLImage imports (the zero-copy pattern EBLib uses) — needs an IDA pass, low priority.

## Evidence log (dated, append-only)

- 2026-12-29 — W6 census. pefile: 2,374 exports (family histogram above), 8 imported DLLs (GLESv2 77 / NStandardLib 96 / FontLib 76 / COREDLL 75 / libegl 10 / NSystemInfoLib 4 / NStorageLib 7 / ole32 3). Byte-verified quotes (A=ASCII, U=UTF-16LE): three `MapRegisterOnSharedMemory(<owner> UGM) PhysicalAddress[%x] SourceSize[%x] pVirtualAddress[%x] (%d)` variants U=1 each; `PhysicalMemory.dll` U=1; `OpenPhysicalMemoryDLL` A=1/U=1; `Already PhysicalMemoryDLL Opened.` U=1; `Cannot Access PhysicalMemory.DLL.` U=1; `GL:UGM usage: Total=%dKB, 2D=%dKB, 3D=%dKB, dynamicSurface=%dkB, [%s] [%u]` U=1; `GL:` prefix U=55; `NGraphicDriver::Open Don't Open DTD Driver` A=1; `DTD1:` U=1; export bytes `?Alloc@NUGM@@QAA?AURGX_Memory@@KH@Z` (mixed-case `RGX_Memory` — an all-caps guess is *not* present); `NOGLES11Manager` A=12, `?NotifySGX@NGraphicsInitializer@@IAAXXZ` A=1, `?MakeCurrent@NOGLES11Manager@@QAAHK@Z` A=1; capture names `CaptureVideoSurface` A=2, `CapturePrimarySurface` A=1; `NProcWindowCanvas` A=41, `proc_canvas_name` A=2. Importers (bank-wide name sweep): HMIManager, Navi_Main, NEventWatcher, CamEvRecv (86 funcs), EBLib, UICommonLib, FontLib, k.waveapic. File: 1,112,576 B RAMIMAGE bank A.
