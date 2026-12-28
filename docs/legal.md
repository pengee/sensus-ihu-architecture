# Legal & Ethics

This page is the publication policy for the repository and CI-enforced in part by `tools/check_sensitive.py`.

## What may be published here

- **Prose analysis** of firmware behavior, architecture, and data flow.
- **Interface descriptions**: exported function names/ordinals, class and method names, struct semantics as understood, numeric constants and file offsets.
- **String catalogs and string tables** extracted from modules when they carry documentation value (error strings, event names, registry paths).
- Diagrams, hex-level **format descriptions** (field tables), and small illustrative examples.
- Derived metadata: sizes, hashes, module inventories.

## What may never be committed

- **Firmware or firmware-derived binaries** of any kind: `.img`, `.bin`, extracted DLL/EXE, nk images, VBFs, `.i64` IDA databases, raw partitions.
- **Disassembly or decompilation listings** (full or substantial).
- **Secrets and keys**: OEM passwords, derived keys (including the HDD ATA password — it is already publicly documented by the community; link, don't copy), secure-region contents.
- **PII**: VINs, phone numbers, MAC addresses, call/history data. Backup-data blobs captured in the wild are stick-private and never enter this repo.
- Full **dump files** or sector images.

## Basis and doctrine

Research targets are **firmware on hardware the researcher owns**, for interoperability and research. Volvo's copyright in the code is respected: the code stays in the analyst's private archive; what is published here is description and factual interface data. This mirrors the standing doctrine across the community ("no Volvo files are distributed" — OpenIHU; "extracted Volvo code stays local, never commit" — SensusProbe tooling header).

A practical rule for contributors: *if a file would still let someone rebuild part of the firmware, it doesn't belong here.*

## Takedowns

If Volvo Cars wishes any content here changed or removed, open an issue on the repository or contact the maintainer (GitHub: `pengee`) — takedown requests are honored first, discussed second.

## Disclaimer

Nothing here is official Volvo information. Infotainment is a vehicle subsystem; modifications or unsafe experimentation can cause damage, cost, or danger. Only ever work on a **parked** vehicle.
