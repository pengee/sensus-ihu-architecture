# Sensus IHU Architecture

A community-maintained, static-analysis reference for the **Volvo Sensus Infotainment Head Unit (IHU)** — SPA platform, Windows CE 7 userland on a Renesas R-Car application processor: how the systems interact, where data flows, and which interfaces are available to applications.

The site is published from `docs/` via mkdocs-material:

- **Live site:** https://pengee.github.io/sensus-ihu-architecture/
- Start at [docs/index.md](docs/index.md) (Home), and read [docs/legal.md](docs/legal.md) before contributing.

## What this is (and is not)

- It is **descriptive analysis**: prose, interface tables, format notes, string/string-table extracts, offsets, and diagrams — based on a CRC-verified IHU 3.2 firmware dump and on publicly-documented community findings.
- It is **not** a firmware distribution. No Volvo binaries, raw dumps, disassembly listings, secrets, or PII are committed — ever. See [docs/legal.md](docs/legal.md).

## Local preview

```bash
pip install -r requirements.txt
mkdocs serve
```

## Origin

Maintained as part of the Sensus homebrew effort (SensusProbe, OpenIHU community). Analysis waves and evidence conventions are described in [docs/contributing.md](docs/contributing.md) and [docs/methodology.md](docs/methodology.md).

*Not affiliated with Volvo Cars. "Volvo" and "Sensus" are trademarks of their owner.*
