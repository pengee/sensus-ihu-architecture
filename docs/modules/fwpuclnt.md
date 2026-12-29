# Module dossier: `fwpuclnt.dll` (Windows Filtering Platform — user-mode policy client)

**Status:** analyzed
**Buckets:** connectivity-security — **Present in:** RAMIMAGE ☑ / SWDL ☑ (size-identical bank copies)
**Evidence base:** IHU 3.2, RAMIMAGE bank A · 111,616 B · 79 name exports · import/export census (pefile) + ASCII/UTF-16 byte sweep + Hex-Rays pass 2026-12-29. PDB: `fwpuclnt.pdb`. WEC2013 Microsoft WFP port (`SYSGEN_NET_WFP` in `files\ceconfig.h`) — not vendor code.

## Role

The **policy-client half of WFP**: every `Fwpm*` export is an MIDL RPC client stub (`FwppProxy*` symbol names) that marshals via `NdrClientCall2` to the **Base Filtering Engine service over `ncalrpc`, endpoint `BFERpcServer`**. [analysis: import table (`RPCRT4.dll`: `NdrClientCall2`, `RpcStringBindingComposeW`, `MesEncodeDynBufferHandleCreate`…) + decompile] There is **no device path** — the image imports no `CreateFile`/`DeviceIoControl`; the control plane terminates in RPC only. `FwpmEngineOpen0` (0x40346510) → `FwppSessionCreate` (0x4034BD6C): binds `L"BFERpcServer"` then `L"IKERpcServer"`, issues `FwppProxyEngineOpen`, and opens a notification event (`CreateEventW` + `RegisterWaitForSingleObject` dispatcher, `FwppSubscriptionCreate`).

## Export surface (real vs stub)

| Export / group | Body | Verdict |
|---|---|---|
| `FwpmEngineOpen0` / `Close0` | session create/teardown + `FwppProxyEngineOpen` RPC | **real** (decompiled 0x40346510 / 0x4034BD6C) |
| `FwpmTransactionBegin/Commit/Abort0` | `FwppProxyTransaction*` stubs | **real** |
| `FwpmProvider*` (Add/DeleteByKey/GetByKey/Enum) | `FwppProxyProvider*` stubs | **real** |
| `FwpmProviderContextAdd0` / `DeleteById0` / `Enum0` / enum handles | `FwppProxyProviderContextAdd` stub | **real** |
| `FwpmFilterAdd0` / `DeleteById0` / `Enum0` / enum handles | `FwppProxyFilterAdd` stub | **real** |
| `FwpmSubLayer*` / `FwpmCallout*` | proxy stubs | **real** |
| `IPsecSaContext*`, `IPsecKeyModule*`, `Ikeext*` | proxy stubs (also bind the IKE leg) | **real** |
| `FwpsOpenToken0` / `FwpsAleExplicitCredentialsQuery0` | 0x1A8 / 0xC0 RPC bodies | **real** |
| `FwpmEventProviderFireNetEvent0` / `IsNetEventTypeEnabled0` | 4-byte thunk → local wrapper (0x4034E294 / 0x4034DF48); no RPC | local trace shim (tracing plane, not filtering) |
| `FwpmFreeMemory0` / `FwpsFreeMemory0` | heap free | local by design |
| `FwpsCallout*` | — | **absent by design** — callout APIs live in `fwpkclnt.dll` (kernel/stack side) |

## Data-flow (who calls it → where it ends)

- **Importers, whole RAMIMAGE bank (pefile sweep, 427 files): exactly two — plus one in the APL app partition (outside the bank):**
  - `NEventWatcher.exe` — 16 imports (`FwpmEngineOpen0`, full `FilterAdd/DeleteById/Enum` + `ProviderContext*` CRUD). Its single installer (0x286DE8, decompiled) opens an engine session, adds 1–2 provider contexts and **per-(remote IPv4, port) filters at layers 0x1002/0x5003**, in one transaction; the paired teardown (0x2879F0) formats a peer IP as a string and deletes the keyed provider-context/filters. **Pinhole manager, not a baseline policy writer.** [analysis: decompile; zero filter-name/provider strings in-image — keys built at runtime]
  - `ikeext.dll` — 29 imports (`IPsecSaContext*`, key-module, `FwpmFilterAdd0`, IKE config). IPsec policy machinery only; no IPsec policy ships in ROM [analysis: empty policy store, see bfe dossier], so it installs nothing for app traffic [inferred].
  - `CommManager.exe` (**APL partition**, `\SD2\APL` — not in the bank sweep) — 11 imports (`EngineOpen/Close`, `Transaction{Begin,Commit,Abort}0`, `SubLayer{Add,DeleteByKey}0`, `Callout{Add,DeleteByKey}0`, `Filter{Add,DeleteById}0`), and it embeds the platform's only default-deny baseline: **70 `CommFW` filter names** (UTF-16; per-peer/per-port allows on `Interface Ethernet STP`, phone-side WLAN absent). This is the client that could make WFP *enforcing at runtime* → [Connectivity §CommManager](../connectivity.md#commmanager). [analysis: pefile import table of the carve, maintainer-verified 2026-12-29]
  - (grep artifact: `wmaparser.dll` carries one stray ASCII `fwpuclnt.dll` byte string at 0x141EC with no import-table entry.)
- **Stack side (context):** `fwpkclnt.dll` — the engine-side library imported by `tcpip.dll`/`l2tp.dll`/`ipnat.dll`/`icmpcallout.dll` — holds the same `BFERpcServer`/`IKERpcServer` client strings and reads `Drivers\Builtin\BFE\Parameters\Policy` directly; `nk.bin` contains the compiled-in ALE engine (`WfpAle*` names also appear 83× in `tcpip.dll`).
- **Termination:** `bfe.dll` service listener on ncalrpc `BFERpcServer` (names byte-verified client **and** server side — an apparent `nBFERpcServer` variant was a UTF-16 scan artifact of an adjacent ASCII `n`).

## Verdict (shared with [bfe.dll dossier](bfe.md))

**Verdict — enforcing?** The WFP control plane is fully real and consistently wired end-to-end (`fwpuclnt.dll` → ncalrpc `BFERpcServer` → `bfe.dll` service), but the **factory image is non-enforcing**: the policy store ships **empty** (zero filters/providers/sublayers, persistent *and* boot-time), no Windows-Firewall (MPSVC) engine exists anywhere in the bank, and `ikeext.dll`'s IPsec machinery has no policy to install [proven]. Two ROM-side writers exist — `NEventWatcher.exe` (per-connection IP/port *permit* pinholes only) — and beyond the bank, the APL app `CommManager.exe` carries the platform's **only default-deny baseline** (70 `CommFW` filters, §above; [Connectivity §CommManager](../connectivity.md#commmanager)). So the live question is *runtime state*, not ROM content: if CommManager installs CommFW at startup — and whether its `Block … All` ALE filters are interface-scoped to `Ethernet STP` or bind every interface — decides enforcement for third-party traffic [open]. Decisive test: `FwpmFilterEnum0` dump from the probe app (one trip). Note the synthesis with [field: Moonlight Overdrive PoC-0 — TCP egress worked 6–8 ms, UDP never left the car]: a loaded CommFW would reproduce that signature *exactly* (outbound internet permits are TCP-specific), so the earlier attribution "host-side firewall only" is no longer the sole explanation — both remain live until the filter dump [analysis; the PoC-0 network did have a firewall, so neither theory is refuted].

## Open questions

1. Does BFE actually reach `RpcServerListen` at boot (registry entry is configured; see [bfe.dll](bfe.md) open questions re `Flags=0x12`) — runtime check: `FwpmEngineOpen0` return value from a test client.
2. NEventWatcher pinhole filters are reached only via a function-pointer table (0x7CBB30) — which handler/driver path triggers them, and are they live in the Volvo build at all?
3. Action type of each pinhole filter (permit vs block variants in the 0x286DE8 template blob at 0x5ABB…0x5AC4): exact field semantics not decoded.
4. The `FwpsAleExplicitCredentialsQuery0`/token path implies per-user ALE auth — meaningless without WFP policy? [presumed inert]

## Evidence log (dated, append-only)

- 2026-12-29 — pefile: 79 exports, imports = CXPORT/COREDLL/RPCRT4 only; bank sweep → fwpuclnt importers: `ikeext.dll` (29) + `NEventWatcher.exe` (16) only; wmaparser false-positive killed (no import entry). Byte greps on the image: `BFERpcServer` utf16=1, `IKERpcServer` utf16=1, `ncalrpc` utf16=23, `Microsoft\WFP\FWPUCLNT` utf16=1, proxy names `FwppProxyEngineOpen/FwppSessionCreate/FwppProxyFilterAdd/FwppProxyProviderContextAdd` ascii=1 each; `NdrClientCall2` ascii=1. IDA (headless, existing `.i64`): decompiled `FwpmEngineOpen0` (0x40346510), `FwppSessionCreate` (0x4034BD6C), event-provider thunks + bodies (0x40349990/0x4034DF48, 0x40349994/0x4034E294). NEventWatcher: xref census of the 16 imports (all in import table only; 1 installer + 2 teardowns + vtable), decompiled 0x286DE8 / 0x287550 / 0x2879F0. Endpoint-mismatch scare resolved: `nBFERpcServer` was a regex seam between ASCII `FwppProxyEngineOpen` and UTF-16 `BFERpcServer` (raw bytes + IDA string check).
