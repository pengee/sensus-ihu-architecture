# Security

Evidence base: IHU 3.2 dump study. **Status: seeded — wave W7.** Descriptive posture: [Legal & Ethics](legal.md).

## Process-level access

The platform has **no process sandbox**: WEC7 gives every process kernel-adjacent primitives, and the OEM added more without authentication [analysis]:

- **`PhysicalMemory.dll`** — maps any caller-chosen physical range, RW, into the calling process; no ACL on any `IOControl` path (details + IDA findings: [Vehicle Data Plane §4](vehicle-data.md#rpm-claim)) → an arbitrary byte window over all RAM.
- **`NProcSharedMemory`** — name-addressed shared regions, no ACL (see [IPC & Buses](ipc-buses.md)).
- The **only real gate found** is HMIManager's FDB client allow-list (~35 names) — a UI-registration gate, not a security boundary [community: OpenIHU].

Consequence for threat model on a modified unit: any installed native app ≈ full read access to everything any process holds, including vehicle signals in flight and user PII in shared memory. Homebrew etiquette: **do not write** to OEM shared memory; do not map other processes' buffers.

## Encrypted / sealed content

- **Registry hives are MIKE-encrypted** (`boot.hv`/`default.hv`/`user.hv`, `MIKE` magic at offset 8); no key-derivation attempt has published results → hive-based config recovery is a dead end [analysis: moonlight-ihu-feasibility §8].
- `UI_COM_SECURE_*` NOR regions: 4 KiB empty stubs on this unit [analysis]; `UI_WLAN_SECURE` mapped but never dumped (open).
- PII at rest: NOR backup-key envelopes contain cleartext-adjacent PII (phone numbers) — audit exists (SensusProbe `analysis_backup_keys_format`); data stays stick-private [field].

## Code-signing & boot integrity

- Signed certificate packages ship in ROM files: `autopriv.p7b`, `autospc.p7b`, `ciroots.p7b`; "Connected Car Root CA" observed in exported logs [analysis: file index; community: aoihu log-export].
- Community install experience shows unsigned VBFs install via the USB/store channels without signature enforcement at the app layer (the "Gracenote" lane works with homebrew-built VBFs) [field: SensusProbe/SensusDoom — effectively proven by the entire homebrew ecosystem].
- **Open:** kernel-level secure-boot status (bootchain of first-stage not captured in our dumps; treat as unknown, not absent).

## Network

Platform drops UDP egress (see [Connectivity](connectivity.md)); firewall modules `bfe.dll`/`fwpuclnt.dll` studied, incl. a hard-permit flag [analysis].

## Open questions

1. Secure boot chain state (needs first-stage material — beyond current dump scope).
2. MIKE — closed unless keys surface; no further effort planned.
3. Certificate store contents & trust anchors (`autopriv.p7b` readable as PKCS#7 — W7).
4. Whether any signature verification happens for `\SD2\APL` binaries at load.
