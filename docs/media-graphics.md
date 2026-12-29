# Media & Graphics

Evidence base: IHU 3.2 dump study. **Status: stub — wave W6.**

## Graphics

- Display 768×1024 portrait; Qt apps render via EGL/GLES (generation-dependent GPU: see [Hardware & Storage](hardware-storage.md)) [community: OpenIHU].
- **`GraphicsLib.dll`** is the OEM graphics hub. Notable pattern recovered: it `LoadLibrary`s **`PhysicalMemory.dll`** and maps physical buffer ranges — debug strings name the shared "UGM" buffers: `MapRegisterOnSharedMemory(HMIManager UGM) PhysicalAddress[%x] SourceSize[%x] pVirtualAddress[%x]` and the `(Navi UGM)` / `(Other)` variants; `MapRegisterOnLocalMemory` for in-process buffers [analysis: string catalog]. This is the sanctioned cross-process zero-copy graphics path — and the reference example of PhysicalMemory usage (see [Vehicle Data Plane](vehicle-data.md#rpm-claim)).
- A working screen-capture primitive exists via OEM GraphicsLib (768×1024 BMP) — implemented by the community tool [`ce-screenshot`](https://github.com/pengee/sensus-ihu) [community].
- GPU DDI `DDI_RGX.dll` + shader binaries (`FragmentShader*.bin`, `VertexShader*.bin` in the ROM file section) [analysis: file index].

## Video pipeline

`DTDVideoRenderer.dll` (the DT-mode video sink) also maps physical memory via the same pattern for frame delivery; decode filters present: H264, MPEG-2/4, VC-1, DivX(+PULL), AVI/MKV/MP4/MPG/ASF splitters [analysis: module index buckets].

**Phone-projection source filters (W5):** the two projection stacks arrive as a pair of DShow sources registered under `Software\MITSUBISHI\VICTORIA4\CarMultiMedia\DShowFilter\SourceFilter\` and disambiguated by hive GUIDs — `{C3521B89-…}` → `DefaultAAP H264 Source` = **`AAPSourceFilter.dll`** (Android Auto) vs `{C524D951-…}` → `DefaultSymbio H264 Source` (CarPlay) — each fed by a named shared-memory H.264 ring written by the producing app (AndroidAuto adapter / DiPO), consumed by the media engine in `NEventWatcher.exe`. Full chain: [AndroidAuto dossier](modules/AndroidAuto.md#video-audio-to-ihu-surfaces) [analysis].

## Cluster display link (APIX2) — added 2026-12-29

The driver display (DIM) is **not** driven by its own SoC graphics from the vehicle side: the IHU composes cluster content zones and streams them over an **APIX2 serial display link** through an **INAP375T** serializer/deserializer — kernel status via `IOControl(SYS_GET_INAP375T_STAT)` (`NEventWatcher` diag surface), app-side link parameters in APS (`APIXTimeoutIHU`, `APIXRetryIHU`, keepalive timer/frequency, `EnableAPIX2Log`). Zone composition = `DIMManager.exe` (GLES + offscreen surfaces through `GraphicsLib`) — see [DIMManager dossier](modules/DIMManager.md). No display/APIX driver appears in the `Drivers` registry, so serializer setup lives in OAL/early boot (open). Base gauge rendering (speed/RPM/fuel) is DIM-ECU-local — the IHU only fills content zones [analysis: DIMManager has zero gauge strings/subscriptions].

## Audio

- CSR Bluetooth chips (`FW_PATCH_CSR8311A08/A12.psr`, `DSP_PATCH_CSR8311A08.pat` in ROM files) → BT audio path on CSR silicon [analysis].
- AMM (audio source manager) arbitration over IPI (`IPI_AMM*`: source change, TACancel, start/end notify) [analysis].
- `FRSOUND` NAND region (factory sound profiles) [analysis: NAND map].
- Watchdog interaction: certain AV paths reset 3.2 units [field: SensusProbe].

## Open questions

1. UGM buffer physical addresses/owners (constants exist in ROM `.rdata` — recover in W6).
2. Whether third parties can allocate UGM buffers or only map known ones.
3. Audio pipeline from tuner/CD to amps (bus routing unknown).
4. Camera/rear-view path (`CamEvRecv.exe` present) — W6.
5. APIX2 frame format & FullAppScreen video transport (GLES→serializer path; trigger `EnableAPIX2Log` on a test build to capture wire traffic).
6. OAL-side serializer setup for INAP375T (no `Drivers` registry entry exists).
