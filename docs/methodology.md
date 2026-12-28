# Methodology & Tooling

Evidence base: the analysis pipeline itself, as run 2026-12-27→28. This page is the reproducibility contract.

## Provenance of the evidence

1. **Capture** — full-device dumps of a parking-lot IHU 3.2: [SensusProbe](https://github.com/pengee/SensusProbe) QZ session (per-part CRC manifest, PC re-hash verified; NOR read twice for freshness) and independently the community [ihu-emmc-dump](https://github.com/elliotnash/ihu-emmc-dump) (same protect-zone behavior). Raw parts + `capture.txt` stay on private media.
2. **Reassembly** — eMMC parts concatenated sequentially → `DSK0.img` (6,878,658,560 B).
3. **Extraction** — `extract-regions.py` (+ `lib/ceframes.py`, `lib/cerom.py`, `lib/wincedecompr.py`) unwraps the LZ4 frame-tables in the unpartitioned tail → `nk.bin`, **PE modules rebuilt**, file section → `RAMIMAGE/RAMIMAGE2/SWDL/SWDL2` + `manifest.json` with per-region hashes. Region names authoritative from `Diag.exe NANDMemoryMap`.
4. **Derived artifacts** (all re-generable): string dumps, carved FAT files, JSON inventories — **local only**, per [Legal & Ethics](legal.md).

## Static analysis workflow

```
module → inventory.py (hashes, PE meta, imports/exports, bucket)
       → strings triage (sigscan.py keyword sweep across all banks; sigctx.py per-module)
       → pexports.py (import/export detail)
       → IDA Pro (MCP-driven; Hex-Rays for behavior) — databases stay local
       → dossier page (docs/modules/<name>.md) + prose on the subsystem page
```

- **String discipline:** keyword vocabularies (vehicle signals, event names, region names) kept in `tools/sigscan.py`; negative results recorded too (e.g. the RPM search).
- **Bank hygiene:** always diff A/B banks before trusting a finding (banks name-identical on this unit — see module index).
- **Claim recording:** everything lands with tags per [Contributing](contributing.md); IDA findings are transcribed as *interface tables + prose*, never disassembly listings.

## Repository tooling

| Tool | Purpose |
|---|---|
| `tools/inventory.py` | regenerate `modules/index.md` + `files-index.md` + local JSON inventory |
| `tools/check_sensitive.py` | CI guard (dumps/PII/secrets/disassembly) |
| `tools/pexports.py`, `sigscan.py`, `sigctx.py` | PE + string triage |
| `tools/fatroots.py`, `fatget.py`, `fatcarve.py`, `fatlist.py` | FAT32 reading from raw images (path get, 8.3-entry carve) |
| `tools/u16scan.py` | UTF-16LE string scans of image ranges |

Run from the repo root; `inventory.py` takes the extraction OUTDIR and writes only the two generated markdown pages into `docs/modules/` (JSON goes to a local path — never committed).

## Waves {#waves}

| Wave | Scope | Exit criteria |
|---|---|---|
| W1 | Boot/storage consolidation | pages complete, seeded OQs filed ✔ this commit |
| W2 | IPC & buses (iccom deep dive, IPI catalog generator) | iccom dossier; per-domain IPI event tables generated |
| W3 | Vehicle data (APS layouts, VF wiring, PhysicalMemory dossier) | live-signal runtime test plan executed or handed off with procedure |
| W4 | App platform (QtArbiter validation, store dispatch) | dossiers for QtArbiter/HMIManager/UICommonLib |
| W5 | Connectivity (WLAN dossier, BT, telematics map) | page 7 fully tagged |
| W6 | Media/graphics + USB (UGM constants, hub tests) | UGM map table; zero-code USB tests run |
| W7 | Diagnostics/security (IPI_Diag, certs, service history) | pages tagged; final gaps list |

## Reproducibility statements

Every page header names its evidence base; `manifest.json` region hashes (local) pin the firmware; capture CRC manifests pin the bytes. If your firmware differs from build 2824/3.2, expect drift and say so on the page.
