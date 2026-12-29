# Security

Evidence base: IHU 3.2 dump study. **Status: seeded — wave W7.** Descriptive posture: [Legal & Ethics](legal.md).

## Process-level access

The platform has **no process sandbox**: WEC7 gives every process kernel-adjacent primitives, and the OEM added more without authentication [analysis]:

- **`PhysicalMemory.dll`** — maps any caller-chosen physical range, RW, into the calling process; no ACL on any `IOControl` path (details + IDA findings: [Vehicle Data Plane §4](vehicle-data.md#rpm-claim)) → an arbitrary byte window over all RAM.
- **`NProcSharedMemory`** — name-addressed shared regions, no ACL (see [IPC & Buses](ipc-buses.md)).
- **Diag plane:** any process can call `IPI_Diag::RequestUds` / post `IPI_DiagUdsEvent` and reach the 14-domain diag-command bus — the gate is Diag's UDS session state (0x10) only, no caller identity; UDS-0x27 enforcement sits upstream (K2L edge/VCPU), not in APL userland [analysis: [Diag.md §UDS lane](modules/Diag.md#uds-lane-answers-oq26)].
- The **only real gate found** is HMIManager's FDB client allow-list (exactly 25 names, W4-verified) — a UI-registration gate, not a security boundary [community: OpenIHU; analysis: [IPC & Buses §FDB](ipc-buses.md#hmi-fdb-lane)].

Consequence for threat model on a modified unit: any installed native app ≈ full read access to everything any process holds, including vehicle signals in flight and user PII in shared memory. Homebrew etiquette: **do not write** to OEM shared memory; do not map other processes' buffers.

## Encrypted / sealed content

- **Registry hives carry `MIKE` framing but cells are plaintext** (`boot.hv`/`default.hv`/`user.hv`, `MIKE` magic at offset 8) — `Drivers\BuiltIn` and value data recover by string extraction; byte-verified 2026-12-28 (`cpucom.dll`, `shm.dll` registrations read directly from `default.hv`). Treat "hive encryption" as **obfuscation, not protection** [analysis; supersedes earlier moonlight §8 conclusion — Retractions below].
- `UI_COM_SECURE_*` NOR regions: 4 KiB empty stubs on this unit [analysis]; `UI_WLAN_SECURE` mapped but never dumped (open).
- PII at rest: NOR backup-key envelopes contain cleartext-adjacent PII (phone numbers) — audit exists (SensusProbe `analysis_backup_keys_format`); data stays stick-private [field].

## Code-signing & boot integrity

- Signed certificate packages ship in ROM files: `autopriv.p7b`, `autospc.p7b`, `ciroots.p7b`; "Connected Car Root CA" observed in exported logs [analysis: file index; community: aoihu log-export].
- Community install experience shows unsigned VBFs install via the USB/store channels without signature enforcement at the app layer (the "Gracenote" lane works with homebrew-built VBFs) [field: SensusProbe/SensusDoom — effectively proven by the entire homebrew ecosystem].
- **Open:** kernel-level secure-boot status (bootchain of first-stage not captured in our dumps; treat as unknown, not absent).

## Network

WFP is real but **factory non-enforcing**: the policy store ships empty, no Windows-Firewall (MPSVC) engine exists, and the only ROM writers add permit-pinholes (`NEventWatcher`) or nothing (`ikeext`); the one default-deny baseline (`CommFW`, 70 filters) is installed at runtime by `CommManager.exe` if at all — live filter state is an open runtime question (one probe dump settles it) [analysis: [bfe](modules/bfe.md)/[fwpuclnt](modules/fwpuclnt.md), [Connectivity §firewall](connectivity.md#firewall-reality)]. IPsec/IKE present, unconfigured.

## Retractions (the record demands these)

- 2026-12-28 — earlier stance "MIKE hives = dead end without OEM key" was wrong about data availability: framing is encrypted-flagged but cells are plaintext. Kept as doctrine change, not deletion.

## Open questions

1. Secure boot chain state (needs first-stage material — beyond current dump scope; `SH.bin` provenance is now the concrete entry point — see backlog).
2. MIKE — what does the framing actually protect (dirty/change regions)? Low priority now that cell data is readable.
3. Certificate store contents & trust anchors (`autopriv.p7b` readable as PKCS#7 — W7).
4. Whether any signature verification happens for `\SD2\APL` binaries at load.
