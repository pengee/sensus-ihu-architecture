# Sources & Credits

The IHU homebrew community made this knowledge possible. This wiki stands on their shoulders; `[community:]` tags point here.

## Projects

| Project | Maintainer | What we take from it |
|---|---|---|
| [OpenIHU](https://github.com/pengee/OpenIHU) | community / openihu.com | boot chain, FDB mechanics, Qt toolchain/packaging, SDK, "no Volvo files" doctrine |
| [SensusProbe](https://github.com/pengee/SensusProbe) | pengee | capture engine; NOR/SWDL/protect-zone/store-dispatch analysis (`docs/analysis_*`, `platform_notes.md`) |
| [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump) | elliotnash | independent full-eMMC dumper; frame-table/OS-tail format, NAND map, ATA note |
| [sensus-sdk](https://github.com/sls13n/sensus-sdk) | sls13n | reconstructed SDK runtime (`Reconstructed_SDK_Documentation.md`, SPA shim, QML parity) |
| [aoihu](https://github.com/venraij/aoihu) | venraij | update chain, VBF 0x10 codec (Okumura LZSS), USB contracts, log export, community-repo index (`research-community-opensource-repos.md`), claim-tag/PRI hygiene tooling |
| [sensus-capture](https://github.com/sls13n/sensus-capture) | sls13n | 3.0 capture heritage, install-channel field evidence |
| [vcm-simulator](https://github.com/sls13n/vcm-simulator) | sls13n | VCM WiFi protocol wire format |
| [SensusDoom](https://github.com/aaayd/SensusDoom) | aaayd | proven app-port template; Gracenote VBF practice; store tooling |
| [SPAppstore / homebrew store](https://github.com/aaayd/SPAppstore) | aaayd et al. | store distribution lane |
| [SensusAndroidAutoPlus](https://github.com/aaayd/SensusAndroidAutoPlus) | aaayd | production CarPlay receiver for the IHU — the only shipping cross-generation app: `docs/DETAILS.md` + `src/video.c` carry the 3.0-vs-3.2 hardware deltas (`VDP1:`/`CPM1:` second-processor decoder lane, DIM text-only on 3.0) and the per-generation repo channels — backbone of [IHU generations](ihu-generations.md) |
| Sasdallas Sensus SDK | sasdallas | CMake WinCE7 SDK + Qt headers + `.def` files (incl. `IVIExtension`, `QtVictoriaIF`). **Upstream `github.com/sasdallas/Sensus` returned 404 on 2026-12-29** (repo removed or made private; account still active) — content cited here is from our local clone `D:\DEV\VS Projects\sensus\SasdallasSensusSDK` (git head fetched while live) |
| [sensus-ihu](https://github.com/sls13n/sensus-ihu) | sls13n | GraphicsLib screen capture, touch console, firewall manager utilities |
| [Moonlight Overdrive](https://github.com/pengee/Moonlight-Overdrive) | pengee | network/firewall field measurements (PoC-0 UDP/TCP), WLAN.exe SH-core findings |
| [sensus-apps](https://github.com/Enzo-Amorim/sensus-apps) | Enzo-Amorim | **IHU 3.2 message table** (`docs/ihu32-messages.csv` — 224 IDs, byte layouts, live-car-verified rows), MIT — the decode reference for the vehicle-data plane ([cross-check](vehicle-data.md#community-message-table)) |
| [sensus-ihu-part-numbers](https://github.com/daifuku-labs/sensus-ihu-part-numbers) | daifuku-labs | community registry of IHU software part numbers per unit/build (CC BY 4.0) - provenance backbone for the [three-build timeline](ihu-generations.md#the-three-build-name-plane-timeline-2027-01-01) |

## Method credits

House style (claim tags, dated evidence, retractions) adopted from SensusProbe/aoihu practice; the sensitive-content guard concept from aoihu's PII checks; legal posture mirrors OpenIHU's "no Volvo files are distributed". Generation-history facts (unit swapability + VIDA certificate reload, mic analog→digital change, third-party performance claims) originate in **spaycetech forum** threads, cited as relayed by aoihu's `RESEARCH.md` — we cite the relay, not the threads directly.

*This list is part of the record — add missing predecessors by PR.*
