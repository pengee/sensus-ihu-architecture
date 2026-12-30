# Module report: `PhysicalMemory.dll` (kernel raw-RAM mapper)

**Status:** analyzed (complete — 15 functions total)
**Buckets:** security / graphics / vehicle-data (myth) — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; full IDA decompile 2026-12-27/28.

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/PhysicalMemory.md).

## Role

A kernel stream driver that maps **arbitrary physical address ranges into a caller's address space**. It is *not* a vehicle-signal source — it is the reason one *can pretend* to read any signal out of RAM. Central to the community "RPM" claim — [verdict below](#rpm-myth).

## Interface [analysis: IDA]

| `IOControl` | Behavior |
|---|---|
| 1 | map physical page range into caller (`MapRegisterExInternal`: `VirtualAllocEx` + `VirtualCopyEx`; target resolved via `GetCallerProcess`) |
| 2 | unmap |
| 3 | map with byte offset/size (`PAGE_READWRITE`, uncached) |
| 4–6 | unmap/variant mappings, incl. a second entry point reached via an obfuscated coredll pointer |

**No address filtering, no credentials, no per-process restriction on any path.** Stream device open name + exact device registration → registry (`Drivers\BuiltIn`, recoverable per [Boot & OS](../boot-os.md#registry-hives)).

## Consumers [analysis: string + import evidence]

| Consumer | Purpose |
|---|---|
| `GraphicsLib.dll` | maps the "HMIManager UGM" / "Navi UGM" physical graphics buffers ([Media & Graphics](../media-graphics.md)) |
| `DTDVideoRenderer.dll` | DTD video overlay buffers |
| `NStandardLib.dll` | `NExtendedMemory` (sibling `PhysicalMemory2.dll` provides the second aperture) |
| `cxport.dll` | CE network-miniport support shim — maps miniport device registers (ordinary driver usage) |
| `NDeviceLib.dll` | name string present, no static import → candidate dynamic load for the RTDS shared aperture ([NDeviceLib](NDeviceLib.md)) — runtime-check |

## RPM myth {#rpm-myth}

Community report: "PhysicalMemory.dll had engine RPM." **There is no RPM anywhere in the DLL** — zero vehicle strings, 15 functions, all generic mapping. What the report actually describes: reading raw RAM where the SH-side message flow lives. RPM never enters M-CPU software (no VF handler, no APS field, no Qt getter); it terminates on the **SH core**, where the VCPU delivers it in a 35-byte message, bytes 5–6 LE ÷2 (community OBD-correlated, 912 samples) [analysis + community]. The SH-4 firmware banks sit in the eMMC tail (`0x166000000`/`0x167000000`) — decoding that message table there is the durable path ([cpucom](cpucom.md)).

## Security posture

Any process that can `CreateFile` the device gets RW on any physical page — IPMMU-protected regions excluded only insofar as `VirtualCopyEx` semantics allow. Combined with the no-ACL shared-memory and unfiltered NEvent lanes, the unit's isolation model is **trust-the-process** — see [Security](../security.md#process-level-access). Homebrew stance: **deliberately not recommended**; everything useful has a supported (or at least stable) route.

## Evidence log

- 2026-12-27 — full decompile, ioctl table, caller mapping mechanism.
- 2026-12-28 — consumer census (`cxport`, `NDeviceLib` candidate); RPM verdict linked to SH-bank location.
